# Assembly order and first boot

Last checked: 2026-12-28. Values change: verify online before concluding.

Use this file for `check-compatibility` when the user asks in what order to assemble a desktop PC, how to prepare the build, or what to do when a new build shows no picture. The exact case, cooler and motherboard manuals win over this list: small cases often impose their own order. "plugin heuristic, not sourced" marks a step no vendor page read here states; keep that label in the answer.

## Safety: before every touch inside

- Before installing, removing or reseating any part: switch the power supply off (O) and unplug the power cord [4][5][6]. Wait until the board LEDs are dark [1]. Put this line in the answer before any reseating step.
- Handle the board and modules against static: an anti-static wrist strap, or touch a metal object first [5].
- Smoke, a burning smell, sparks or any sign of an electrical fault: stop using the PC and unplug it at once [10], do not wait for memory training, do not try to diagnose it powered [10]. If the cord, plug or outlet is damaged or hot, do not touch it: cut the power at the breaker (plugin heuristic, not sourced). Do not power on again until the cause is found: no test boot or minimal boot, even when a visual check finds nothing; have it checked by a repair service.
- Never open the power supply [7].

## 1. Before starting

- Read the motherboard, cooler and case manuals (RAM slots, M.2 slots, mounting order, PSU position) [1]. If a paper copy is missing, take the manual from the maker's site.
- Tools: a Phillips #2 screwdriver, and a #0 for M.2 screws. A magnetic tip helps keep screws from falling and should not damage components [1].
- Watch a build in the same case (plugin heuristic, not sourced).

## 2. Order

The case decides the order of steps 6 to 9. Some cases offer several PSU positions, which change the room left for the graphics card or a radiator (the Lian Li A3-mATX lists front and side mounts [8]): settle the PSU position from the exact manual before mounting anything.

1. Case first, while it is empty: change or move front fans and anything screwed from inside, because a mounted board or cooler can block the screwdriver (plugin heuristic, not sourced).
2. On the board, outside the case: CPU, RAM, M.2 drives, then the air cooler when the case manual allows it (plugin heuristic, not sourced). For a liquid cooler, fit only the mounting bracket. Tighten cooler screws in a cross pattern [1].
3. RAM: fill the slots the board manual names for the number of modules [1].
4. Optional test run outside the case [1]: on a large table [1], board on a non-conductive surface such as its box (plugin heuristic, not sourced), nothing metal on or under it [6], CPU cooler mounted and its fan or pump connected before any power-on [6]. Connect the 24-pin and CPU power, and the graphics card if used [1]. Then switch off and unplug again [1].
5. Check the case standoffs match the board; add none that are not needed, and do not drag the board across them [1].
6. Screw the board in without overtightening [2].
7. Mount the power supply in the chosen position [1], then connect the 24-pin and CPU power to the board [1].
8. Cooling: finish the cooler or radiator, then connect cooler, pump and case fans to the headers the board manual names (plugin heuristic, not sourced).
9. Front panel: connect the power switch and the other case leads as the board manual shows (plugin heuristic, not sourced).
10. Graphics card: push it in until it clicks where the slot has a latch, screw the bracket, connect its power cables [1].

## 3. First boot

- Check the CPU cooler is mounted and connected [6]. Boot once before the final cable management (plugin heuristic, not sourced).
- Plug the monitor into the graphics card, not the motherboard, when the build has one [1].
- A black screen has several causes. Look at the board's indicators first. The ROG Strix B850-G lists Q-LEDs for CPU, DRAM, VGA and boot device [9]; other boards differ, so read the exact manual.
- AMD AM5, DRAM indicator lit, no sign of danger: the memory may be training, on a first boot or after a memory or setting change. An ASUS community forum moderator gives about 5 to 15 minutes, with Q-code 15 or the yellow DRAM Q-LED, and says not to interrupt it [3]. This is a forum figure (low confidence), not a threshold for every system.
- CPU, VGA or boot-device indicator lit, or none: do not assume training; check that part and its power cables.
- Still no start: switch off and unplug (Safety), then reseat the RAM [1].

## 4. After

- Keep the boxes, manuals and spare screws, sorted, for a return, a resale or a later change (plugin heuristic, not sourced).

## Not verified

- No AMD or board-maker manual statement on AM5 training time was read; the duration comes from a forum post.
- No vendor page read for: the case-first and board-first order, the board box as a test surface, the cooling and front-panel connection steps, the breaker advice for a damaged cord, booting before cable management, keeping the boxes.
- No case manual was read for a case-specific order, including the DAN A3-mATX (its product page only gives the PSU positions).

## Sources

1. Intel, How to Build a Gaming PC, https://www.intel.com/content/www/us/en/gaming/resources/how-to-build-a-gaming-pc.html, read 2026-12-28, partial (stored copy) (medium)
2. ASUS, Motherboard Installation Guide, https://dlcdnets.asus.com/pub/ASUS/mb/13MANUAL/E_MB_Installation_Guide_EM_WEB.pdf, read 2026-12-28, partial (medium)
3. ASUS ROG forum, Understanding memory training on AMD AM5 motherboards, https://rog-forum.asus.com/t5/amd-800-series/understanding-memory-training-on-amd-am5-motherboards-q-code-15/td-p/1099400, read 2026-12-28, partial (stored copy), forum post (low)
4. Intel, Why won't my computer turn on, https://www.intel.com/content/www/us/en/gaming/resources/why-wont-my-computer-turn-on.html, read 2026-12-28, partial (medium)
5. MSI, motherboard warning and safety notice, https://download-2.msi.com/archive/mnu_exe/mb/EMI/mb-Warning-Safety-Notice-EN.pdf, read 2026-12-28, partial (stored copy) (medium)
6. Gigabyte, Z890 D Plus manual, installation precautions, https://download.gigabyte.com/FileList/Manual/mb_manual_z890-d-plus_1002_e.pdf, read 2026-12-28, partial (another board: general precautions only) (medium)
7. Phanteks, Revolt SFX manual, https://phanteks.com/wp-content/uploads/2024/06/Revolt-SFX-HP-Manual-v1.0-WEB.pdf, read 2026-12-28, partial (medium)
8. Lian Li, A3-mATX product page, https://lian-li.com/product/a3-matx/, read 2026-12-28, partial (stored copy) (medium)
9. ASUS, ROG Strix B850-G Gaming WiFi specifications, https://rog.asus.com/fr/motherboards/rog-strix/rog-strix-b850-g-gaming-wifi/spec/, read 2026-12-28, partial (high)
10. Lenovo, Conditions that require immediate action (a general PC safety notice, not specific to these boards), https://download.lenovo.com/pccbbs/pubs/m70s_m80s/html_en/en/Conditions_that_require_immediate_action.html, read 2026-12-28, partial (stored copy) (medium)
