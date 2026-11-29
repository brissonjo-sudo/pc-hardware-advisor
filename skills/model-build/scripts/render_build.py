"""Place the parts of a build scene, check clearances, and write one self-contained 3D viewer page.

Usage:
  python render_build.py build.json out.html   # validate, place, check, print the checks table, write the page
  python render_build.py --self-test           # run the built-in fixture

Standard library only. Units are millimetres. World axes: x left to right seen from the front,
y bottom to top, z front to back; the origin is the front-bottom-left corner of the case interior.
"""
import json
import math
import sys
from itertools import combinations
from pathlib import Path

HERE = Path(__file__).resolve().parent
TEMPLATE = HERE.parent / "assets" / "build-viewer.html"
MARKER = "/*BUILD_DATA*/null"
TYPES = {"motherboard", "cooler", "fan", "ram", "gpu", "psu", "radiator", "display", "box", "cable"}
BASIS = ["official", "standard", "secondary", "photo", "other-model", "assumed"]  # best to worst
NEAR_MM = 5  # plugin heuristic, not sourced: pairs closer than this are listed
AXES = {"+x": (1, 0, 0), "-x": (-1, 0, 0), "+y": (0, 1, 0), "-y": (0, -1, 0), "+z": (0, 0, 1), "-z": (0, 0, -1)}


class SceneError(ValueError):
    pass


def add(a, b):
    return tuple(x + y for x, y in zip(a, b))


def mul(v, k):
    return tuple(x * k for x in v)


def cross(a, b):
    return (a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0])


def axis(name, where):
    if isinstance(name, (list, tuple)) and len(name) == 3:
        return tuple(name)
    if name not in AXES:
        raise SceneError(f"{where}: axis must be one of {sorted(AXES)}, got {name!r}")
    return AXES[name]


def frame(spec, where, default=("+x", "+y", "+z")):
    """Return (right, up, normal) unit axes; right defaults to up x normal."""
    spec = spec or {}
    up = axis(spec.get("up", default[1]), where)
    normal = axis(spec.get("normal", default[2]), where)
    right = axis(spec["right"], where) if "right" in spec else cross(up, normal)
    if sum(abs(c) for c in cross(up, normal)) == 0 or abs(sum(r * c for r, c in zip(right, cross(up, normal)))) != 1:
        raise SceneError(f"{where}: up, normal and right must be three different axes")
    return right, up, normal


def basis(value, where):
    value = value or "assumed"
    if value not in BASIS:
        raise SceneError(f"{where}: basis must be one of {BASIS}, got {value!r}")
    return value


def worst(*values):
    return max(values, key=BASIS.index)


def positive(values, n, where):
    if not (isinstance(values, list) and len(values) == n and all(isinstance(v, (int, float)) and v > 0 for v in values)):
        raise SceneError(f"{where}: needs {n} positive numbers in mm, got {values!r}")
    return [float(v) for v in values]


def to_world(part, u, v, n):
    """Local point (u along right, v along up, n along normal, from the part's min corner) to world."""
    r, up, nn = part["frame"]
    return add(part["min"], add(mul(r, u), add(mul(up, v), mul(nn, n))))


def anchors(part):
    """Named anchors a part offers its children: point, child frame, default align, basis."""
    t, (w, h, d), o = part["type"], part["dims"], part.get("opts", {})
    r, up, nn = part["frame"]
    out = {}
    if t == "motherboard":
        layout = o.get("layout", {})
        rows = [("socket", [layout.get("socket", {})]), ("dimm", layout.get("dimms", {})), ("pcie", layout.get("pcie", {}))]
        for key, entry in rows:
            if key == "socket":
                entry = entry[0]
                pts = [entry["at"]] if "at" in entry else [[w * 0.45, h * 0.3]]
            else:
                pts = entry.get("at", [])
            b = basis(entry.get("basis") if "at" in entry else "assumed", f"{part['id']} layout {key}")
            for i, (from_io, from_top) in enumerate(pts, 1):
                name = key if key == "socket" else f"{key}{i}"
                p = to_world(part, from_io, h - from_top, d)
                if key == "pcie":  # card length away from the I/O edge, height out of the board, body downwards
                    out[name] = (p, (r, nn, mul(up, -1)), [1, 1, 1], b)
                else:
                    out[name] = (p, (r, up, nn), [0, 0, 1], b)
    elif t == "cooler":
        clear = o.get("ram_clearance")
        b = basis(clear.get("basis"), f"{part['id']} ram_clearance") if clear else "assumed"
        n_edge, n_align = (clear["value"], 1) if clear else (d, -1)
        faces = {"fan-io": (0, mul(r, -1)), "fan-far": (w, r), "fan-mid": (w / 2, r)}  # io: the face toward the board's I/O edge
        for name, (u, out_dir) in faces.items():
            p = to_world(part, u, h / 2, n_edge)
            right = cross(nn, out_dir)
            out[name] = (p, (right, nn, out_dir), [0, n_align, 0 if name == "fan-mid" else 1], b)
    return out


def place(parts_in, case):
    by_id, placed = {}, []
    W, H, D = case["inner"]
    case_part = {"id": "case", "type": "case", "dims": (W, H, D), "frame": (AXES["+x"], AXES["+y"], AXES["+z"]),
                 "min": (0.0, 0.0, 0.0), "chain": case["basis"]}
    case_anchors = {}
    for name, m in case.get("mounts", {}).items():
        where = f"case mount {name}"
        if not (isinstance(m.get("at"), list) and len(m["at"]) == 3):
            raise SceneError(f"{where}: 'at' needs [x, y, z] in mm")
        case_anchors[name] = (tuple(float(c) for c in m["at"]), frame(m, where), m.get("align", [0, 0, 1]), basis(m.get("basis"), where))
    by_id["case"] = (case_part, case_anchors)
    pending = list(parts_in)
    while pending:
        progressed = False
        for raw in list(pending):
            parent = raw.get("on")
            if parent and parent not in by_id:
                continue
            part = resolve(raw, by_id)
            by_id[part["id"]] = (part, anchors(part) if part["type"] != "cable" else {})
            placed.append(part)
            pending.remove(raw)
            progressed = True
        if not progressed:
            raise SceneError(f"parts placed on unknown or circular parents: {[p.get('id') for p in pending]}")
    return placed


def resolve(raw, by_id):
    pid = raw.get("id")
    where = f"part {pid!r}"
    if not pid or pid in by_id:
        raise SceneError(f"{where}: missing or duplicate id")
    if raw.get("type") not in TYPES:
        raise SceneError(f"{where}: type must be one of {sorted(TYPES)}")
    part = {k: raw[k] for k in ("id", "type", "name", "opts", "source", "color") if k in raw}
    part["check"] = raw.get("check", raw["type"] != "cable")
    if raw["type"] == "cable":
        pts = raw.get("points")
        if not (isinstance(pts, list) and len(pts) >= 2):
            raise SceneError(f"{where}: a cable needs 'points', a list of [x, y, z]")
        part.update(points=pts, check=False, chain="assumed", dims=(0, 0, 0), frame=None, min=None)
        return part
    part["dims"] = tuple(positive(raw.get("dims"), 3, f"{where} dims"))
    w, h, d = part["dims"]
    dims_b, pos_b = basis(raw.get("dims_basis"), f"{where} dims_basis"), basis(raw.get("pos_basis"), f"{where} pos_basis")
    if "anchor" in raw:
        parent, avail = by_id[raw.get("on", "case")]
        if raw["anchor"] not in avail:
            raise SceneError(f"{where}: anchor {raw['anchor']!r} not offered by {parent['id']!r} (offers {sorted(avail)})")
        point, fr, align, anchor_b = avail[raw["anchor"]]
        if "frame" in raw:
            fr = frame(raw["frame"], where)
        align = raw.get("align", align)
        r, up, nn = fr
        center = add(point, add(mul(r, align[0] * w / 2), add(mul(up, align[1] * h / 2), mul(nn, align[2] * d / 2))))
        off = raw.get("offset", [0, 0, 0])  # in the parent's local axes (right, up, normal)
        pr, pu, pn = parent["frame"]
        center = add(center, add(mul(pr, off[0]), add(mul(pu, off[1]), mul(pn, off[2]))))
        part["chain"] = worst(dims_b, pos_b if "pos_basis" in raw else anchor_b, anchor_b, parent["chain"])
    elif "center" in raw:
        c = raw["center"]
        if not (isinstance(c, list) and len(c) == 3 and all(isinstance(x, (int, float)) for x in c)):
            raise SceneError(f"{where}: center needs [x, y, z] in mm")
        center = tuple(float(x) for x in c)
        fr = frame(raw.get("frame"), where)
        part["chain"] = worst(dims_b, pos_b)
    else:
        raise SceneError(f"{where}: give 'center' [x, y, z] or 'on' + 'anchor'")
    part["frame"] = fr
    r, up, nn = fr
    part["center"] = center
    part["min"] = add(center, mul(add(mul(r, w), add(mul(up, h), mul(nn, d))), -0.5))
    part["dims_basis"], part["parent"] = dims_b, raw.get("on")
    return part


def box(part):
    r, up, nn = part["frame"]
    half = [sum(abs(a[i]) * s / 2 for a, s in zip((r, up, nn), part["dims"])) for i in range(3)]
    return [part["center"][i] - half[i] for i in range(3)], [part["center"][i] + half[i] for i in range(3)]


def gap(a, b):
    """Positive: clear distance in mm. Negative: overlap depth (smallest axis of the intersection)."""
    (a0, a1), (b0, b1) = box(a), box(b)
    sep = [max(b0[i] - a1[i], a0[i] - b1[i]) for i in range(3)]
    if all(s < 0 for s in sep):
        return round(max(sep), 1)
    return round(math.sqrt(sum(max(0.0, s) ** 2 for s in sep)), 1)


def same_row(a, b):
    """Two fans on case mounts of the same panel touch by design: never listed unless they overlap."""
    return a["type"] == b["type"] == "fan" and a.get("parent") in (None, "case") and b.get("parent") in (None, "case")         and a["frame"][2] == b["frame"][2]


def verdict(g, chain):
    if chain in ("other-model", "assumed"):
        return "not verified"
    state = "conflict" if g < 0 else "fits"
    note = {"secondary": " (secondary source)", "photo": " (estimate from photo)"}.get(chain, "")
    return state + note


def checks(placed, case, explicit):
    rows, seen = [], set()
    solid = [p for p in placed if p["check"]]
    ids = {p["id"]: p for p in solid}
    for c in explicit:
        a, b = ids.get(c.get("a")), ids.get(c.get("b"))
        if not (a and b):
            raise SceneError(f"check {c}: 'a' and 'b' must be checked part ids")
        g = gap(a, b)
        rows.append({"a": a["id"], "b": b["id"], "label": c.get("label", ""), "gap": g,
                     "basis": worst(a["chain"], b["chain"]), "verdict": verdict(g, worst(a["chain"], b["chain"]))})
        seen.add(frozenset((a["id"], b["id"])))
    for a, b in combinations(solid, 2):
        if frozenset((a["id"], b["id"])) in seen or a.get("parent") == b["id"] or b.get("parent") == a["id"]:
            continue
        g = gap(a, b)
        if g >= 0 and same_row(a, b):
            continue
        if g < NEAR_MM:
            ch = worst(a["chain"], b["chain"])
            rows.append({"a": a["id"], "b": b["id"], "label": "", "gap": g, "basis": ch, "verdict": verdict(g, ch)})
    W, H, D = case["inner"]
    for p in solid:
        lo, hi = box(p)
        out = max([-lo[0], -lo[1], -lo[2], hi[0] - W, hi[1] - H, hi[2] - D])
        if out > 0:
            ch = worst(p["chain"], case["basis"])
            rows.append({"a": p["id"], "b": "case", "label": "outside the case interior", "gap": round(-out, 1),
                         "basis": ch, "verdict": verdict(-out, ch)})
    return rows


def build(scene):
    case = scene.get("case") or {}
    case["inner"] = positive(case.get("inner"), 3, "case inner")
    case["basis"] = basis(case.get("basis"), "case basis")
    placed = place(scene.get("parts", []), case)
    rows = checks(placed, case, scene.get("checks", []))
    resolved = [{k: p.get(k) for k in ("id", "type", "name", "opts", "color", "dims", "center", "frame", "chain", "points")}
                for p in placed]
    return {"title": scene.get("title", "Build"), "lang": scene.get("lang", "en"), "case": case, "parts": resolved, "checks": rows}, rows


def table(rows):
    lines = ["| Pair | Gap (mm) | Basis | Verdict |", "|---|---|---|---|"]
    for r in rows:
        pair = f"{r['a']} / {r['b']}" + (f" ({r['label']})" if r["label"] else "")
        lines.append(f"| {pair} | {r['gap']:+.1f} | {r['basis']} | {r['verdict']} |")
    return "\n".join(lines)


def render(scene_path, out_path):
    scene = json.loads(Path(scene_path).read_text(encoding="utf-8"))
    data, rows = build(scene)
    template = TEMPLATE.read_text(encoding="utf-8")
    if template.count(MARKER) != 1:
        raise SceneError(f"template marker {MARKER} not found once in {TEMPLATE}")
    payload = json.dumps(data, ensure_ascii=False).replace("</", "<\\/")
    Path(out_path).write_text(template.replace(MARKER, payload), encoding="utf-8")
    print(table(rows))
    print(f"\nWrote {out_path}")


FIXTURE = {
    "title": "self-test",
    "case": {"inner": [200, 400, 400], "basis": "official",
             "mounts": {"tray": {"at": [190, 220, 200], "normal": "-x", "up": "+y", "right": "-z", "basis": "official"}}},
    "parts": [
        {"id": "mb", "type": "motherboard", "dims": [244, 244, 1.6], "dims_basis": "standard", "on": "case", "anchor": "tray",
         "opts": {"layout": {"socket": {"at": [120, 80], "basis": "official"}, "dimms": {"at": [[175, 70]], "basis": "official"}}}},
        {"id": "cooler", "type": "cooler", "dims": [75, 138, 155], "dims_basis": "official", "on": "mb", "anchor": "socket",
         "opts": {"ram_clearance": {"value": 42, "basis": "other-model"}}},
        {"id": "fan", "type": "fan", "dims": [120, 120, 25], "dims_basis": "official", "on": "cooler", "anchor": "fan-far"},
        {"id": "ram", "type": "ram", "dims": [7, 133, 43], "dims_basis": "official", "on": "mb", "anchor": "dimm1"},
        {"id": "big", "type": "box", "dims": [50, 50, 50], "dims_basis": "official", "center": [30, 30, 30], "pos_basis": "official"},
        {"id": "row1", "type": "fan", "dims": [120, 120, 25], "dims_basis": "official", "center": [60, 380, 300], "frame": {"normal": "-y", "up": "+z"}, "pos_basis": "official"},
        {"id": "row2", "type": "fan", "dims": [120, 120, 25], "dims_basis": "official", "center": [60, 380, 180], "frame": {"normal": "-y", "up": "+z"}, "pos_basis": "official"},
        {"id": "far", "type": "box", "dims": [10, 10, 10], "dims_basis": "official", "center": [30, 30, 62], "pos_basis": "official"},
    ],
    "checks": [{"a": "ram", "b": "fan", "label": "RAM under the cooler fan"}],
}


def self_test():
    data, rows = build(json.loads(json.dumps(FIXTURE)))
    got = {(r["a"], r["b"]): r for r in rows}
    ram_fan = got[("ram", "fan")]
    assert ram_fan["gap"] < 0 and ram_fan["verdict"] == "not verified", ram_fan  # 43 mm module, 42 mm clearance of another model
    assert got[("big", "far")]["verdict"] == "fits" and 0 < got[("big", "far")]["gap"] < NEAR_MM, got[("big", "far")]
    assert ("row1", "row2") not in got and ("row2", "row1") not in got, "touching fans of one row listed"
    mb = next(p for p in data["parts"] if p["id"] == "mb")
    assert mb["frame"][0] == (0, 0, -1) and mb["chain"] == "standard", mb
    try:
        build({"case": {"inner": [1, 1, 1]}, "parts": [{"id": "x", "type": "fan", "dims": [1, 1, 1], "on": "nope", "anchor": "a"}]})
    except SceneError:
        pass
    else:
        raise AssertionError("unknown parent accepted")
    print(table(rows))
    print("self-test passed")


if __name__ == "__main__":
    try:
        if sys.argv[1:] == ["--self-test"]:
            self_test()
        elif len(sys.argv) == 3:
            render(sys.argv[1], sys.argv[2])
        else:
            sys.exit(__doc__)
    except SceneError as exc:
        sys.exit(f"scene error: {exc}")
