# Scene schema for `render_build.py`

One JSON file describes the build. The script places each part, checks the clearances and writes one HTML page (three.js, loaded from cdn.jsdelivr.net, version pinned). Units are millimetres.

## World axes

Origin: the front-bottom-left corner of the case interior, seen from the front. `x` runs left to right, `y` bottom to top, `z` front to back. Axis names: `+x`, `-x`, `+y`, `-y`, `+z`, `-z`. Through the left panel (the usual glass side), the rear is on the left and the front on the right.

These axes are left-handed. Give `normal` and `up` only: the script derives `right` as normal x up, and refuses a `right` that disagrees, because it would mirror the part. The viewer flips z once for three.js.

## Basis of a value

Every dimension and every position carries a basis. The script propagates the worst basis along the chain (case, mount, parent, part) and sets the verdict of each check from it.

| Basis | Meaning | Verdict of a check that uses it |
|---|---|---|
| `official` | Read on the maker's page or manual of the exact model | fits or conflict |
| `standard` | A form-factor standard row of `${CLAUDE_PLUGIN_ROOT}/references/form-factors-cases.md` | fits or conflict |
| `secondary` | Read for the exact model on a retailer page, a review or a search snippet | fits or conflict, marked "secondary source" |
| `photo` | Estimated from a photo of a real build of the same model, or of the manual drawing without a figure. It shows an arrangement (which part is beside, above or in front of which), not millimetres | not verified |
| `other-model` | Read for another model or variant (an EVO for a Digital, another board's manual) | not verified |
| `assumed` | No source; the default when the field is missing | not verified |

## Top level

```json
{"title": "...", "lang": "en", "case": {...}, "parts": [...], "checks": [...]}
```

`lang`: `en` or `fr` for the page's labels. Part names are shown as written.

## Case

```json
"case": {"name": "...", "outer": [W, H, D], "inner": [W, H, D], "basis": "official", "wall": 3,
         "panels": {"left": "glass", "right": "mesh", "top": "mesh", "front": "solid", "bottom": "solid", "rear": "solid"},
         "color": "#eceae6", "mounts": {"tray": {...}, "top1": {...}}}
```

- `outer`: published outer width, height without the feet, and depth. Give it whenever it is published: the script refuses an interior that, with a wall on each side (`wall`, 3 mm by default), is larger than the case.
- `inner`: interior width, height and depth. A case page usually gives the outer size: interior = outer minus the walls, basis of the lesser source.
- `panels`: `glass`, `mesh`, `solid` or `open`.
- `mounts`: named points where parts attach. Each mount: `"at": [x, y, z]`, `"normal"` (the direction the part faces, away from the wall), `"up"`, optional `"align"`, `"basis"`.
  - The motherboard mount `tray`: `at` is where the centre of the board's back face sits; `normal` points from the tray into the case, `up` to the board's top edge; the board's rear I/O edge is then on its left, seen face-on (tray on the right side: `normal` `-x`, `up` `+y`).
  - A fan or radiator mount: `at` is the centre of the mounting face; `normal` points into the case.

## Parts

```json
{"id": "cooler", "name": "...", "type": "cooler", "dims": [w, h, d], "dims_basis": "official",
 "on": "mb", "anchor": "socket", "offset": [0, 0, 0], "pos_basis": "official", "opts": {...}, "source": "URL"}
```

- `dims`: `w` along the part's right axis, `h` along its up axis, `d` along its normal.
- Placement, one of:
  - `"on"` (a part id, default `case`) + `"anchor"`: the part sits on that anchor. The anchor point is the centre of the part's back face unless `align` says otherwise. `offset` moves it along the parent's own right, up and normal axes (raise a cooler fan by 3 mm: `[0, 0, 3]` on a cooler).
  - `"center": [x, y, z]` with an optional `"frame": {"normal", "up"}`.
- `align`: `[r, u, n]`, each `1` (the anchor is at the part's low edge on that axis), `0` (centre) or `-1` (high edge).
- `pos_basis`: basis of the position; when missing on an anchored part, the anchor's basis applies.
- `"check": false` keeps a part out of the clearance checks (cables are always out).

### Types, dimensions and anchors

| Type | `dims` (w, h, d) | Anchors offered | Useful `opts` |
|---|---|---|---|
| `motherboard` | width, height, thickness (1.6) | `socket`, `dimm1`..., `pcie1`... | `layout` (below), `white`, `io_light` |
| `cooler` (tower air cooler) | heatsink depth along the board's right axis, width, height from the board | `fan-io`, `fan-far`, `fan-mid` | `towers`, `heatpipes`, `ram_clearance`, `fin_clearance`, `display`, `white` |
| `fan` | size, size, thickness | none | `rgb`, `rgb_color`, `white`, `blades` |
| `ram` | thickness, module length, module height | none | `color`, `accent`, `rgb` |
| `gpu` | length, height, thickness | none | `fans`, `white` |
| `psu` | width, height, depth; the intake fan is drawn on the width x depth face, on the `up` side, the modular connectors opposite `normal` | none | `color` |
| `radiator` | length, width, thickness | none | `color` |
| `display` | width, height, thickness; `up` is the direction of the screen's top edge, so its text reads upright | none | `text` (lines) |
| `box` | any block (SSD, hub, reservoir) | none | `color` |
| `cable` | no `dims`; `"points": [[x, y, z], ...]` in world mm | none | `width`, `color` |

Motherboard `layout`, distances on the component side, measured from the board's rear I/O edge and from its top edge, with a basis per group:

```json
"layout": {"socket": {"at": [from_io, from_top], "basis": "photo"},
           "dimms": {"at": [[from_io, from_top], ...], "basis": "official"},
           "pcie": {"at": [[from_io, from_top], ...], "basis": "official"},
           "io": {"size": [depth, length, height], "from_top": 10, "basis": "official"}}
```

A DIMM point is the slot's centre; a PCIe point is the slot's end on the I/O side. A missing socket is drawn at a default place with basis `assumed`. `io` is the block of rear connectors: its depth from the I/O edge, its length along that edge, its height above the board. The script adds it as a checked part (`<board id>-io`, a reserved id that no other part may use), so a rear or top fan cannot pass through it unnoticed; when `size` or `from_top` is missing, the default block is checked as `assumed`.

Cooler anchors: `fan-far` is the face away from the I/O edge (usually over the memory), `fan-io` the face toward it, `fan-mid` the gap of a twin tower. With `"ram_clearance": {"value": 42, "basis": "official"}` the fan's lower edge sits that height above the board; without it, the fan's top is flush with the heatsink top (basis `assumed`). A heatsink depth published with its fans: subtract the fans' thickness, same basis. `ram_clearance` is for the fan. Memory against the heatsink itself needs `"fin_clearance": {"value": 45, "basis": "official"}`, the height of the lowest fin above the board: without it that pair is not verified, because the cooler's full box is not its shape over the memory.

A GPU on `pcieN` runs away from the I/O edge, stands out of the board by its height, and its body hangs on the side away from the top edge.

## Checks

The script lists every pair of checked parts closer than 5 mm (plugin heuristic, not sourced), every part outside the case interior, and every pair named in `checks`:

```json
"checks": [{"a": "ram1", "b": "cooler-fan", "label": "memory under the cooler fan"}]
```

A parent and its direct child are never checked against each other, nor two fans on case mounts facing the same way (one row) unless they overlap. The gap is the clear distance between the two bounding boxes; a negative gap is the overlap depth. Decorative detail (blades, fins, heatpipes, slots, heatsinks drawn on a board) is never checked: only the `dims` boxes are.

## Generic example

```json
{"title": "Example", "lang": "en",
 "case": {"inner": [210, 450, 430], "basis": "official", "panels": {"left": "glass"},
          "mounts": {"tray": {"at": [205, 260, 215], "normal": "-x", "up": "+y", "basis": "official"}}},
 "parts": [
  {"id": "mb", "type": "motherboard", "dims": [305, 244, 1.6], "dims_basis": "standard", "on": "case", "anchor": "tray",
   "opts": {"layout": {"socket": {"at": [120, 70], "basis": "official"}, "dimms": {"at": [[185, 60], [203, 60]], "basis": "official"}}}},
  {"id": "cooler", "type": "cooler", "dims": [70, 135, 155], "dims_basis": "official", "on": "mb", "anchor": "socket",
   "opts": {"ram_clearance": {"value": 40, "basis": "official"}}},
  {"id": "cooler-fan", "type": "fan", "dims": [120, 120, 25], "dims_basis": "official", "on": "cooler", "anchor": "fan-far"},
  {"id": "ram1", "type": "ram", "dims": [7, 133, 35], "dims_basis": "official", "on": "mb", "anchor": "dimm1"}
 ],
 "checks": [{"a": "ram1", "b": "cooler-fan", "label": "memory under the cooler fan"}]}
```
