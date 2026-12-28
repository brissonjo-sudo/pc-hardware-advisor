# Assembly order and first boot

Last checked: 2026-12-28. Values change: verify online before concluding.

Use this file for `check-compatibility` when the user asks in what order to assemble a desktop PC, how to prepare the build, or what to do when a new build shows no picture. The exact case, cooler and motherboard manuals win over this list: small cases often impose their own order. "plugin heuristic, not sourced" marks a step no vendor page read here states; keep that label in the answer.

## 1. Before starting

- Read the motherboard, cooler and case manuals (RAM slots, M.2 slots, mounting order) [1]. If a paper copy is missing, take the manual from the maker's site.
- Tools: a Phillips #2 screwdriver, and a #0 for M.2 screws. A magnetic tip helps keep screws from falling and should not damage components [1].
- Watch a build in the same case (plugin heuristic, not sourced).

## 2. Order

1. Case first, while it is empty: change or move front fans and anything screwed from inside, because a mounted board or cooler can block the screwdriver (plugin heuristic, not sourced).
2. On the board, outside the case: CPU, RAM, M.2 drives, then the air cooler when the case manual allows it (plugin heuristic, not sourced). For a liquid cooler, fit only the mounting bracket. Tighten cooler screws in a cross pattern [1].
3. RAM: fill the slots the board manual names for the number of modules [1].
4. Optional test run outside the case before mounting [1].
5. Check the case standoffs match the board; add none that are not needed, and do not drag the board across them [1].
6. Screw the board in without overtightening [2].
7. Graphics card: push it in until it clicks where the slot has a latch, screw the bracket, connect its power cables [1].

## 3. First boot

- Boot once before the final cable management (plugin heuristic, not sourced).
- Plug the monitor into the graphics card, not the motherboard, when the build has one [1].
- AMD AM5: the first boot, or one after a memory or setting change, may show no picture while the memory trains. An ASUS community forum moderator gives about 5 to 15 minutes, with Q-code 15 or the yellow DRAM Q-LED on ASUS boards, and says not to interrupt it [3]. Treat the duration as a forum figure (low confidence), and read the board manual for what its LEDs mean.
- Still no start after that: reseat the RAM first [1].

## 4. After

- Keep the boxes, manuals and spare screws, sorted, for a return, a resale or a later change (plugin heuristic, not sourced).

## Not verified

- No AMD or board-maker manual statement on AM5 training time was read; the duration comes from a forum post.
- No vendor page read for: the case-first and board-first order, booting before cable management, keeping the boxes.
- DAN A3-mATX and other case-specific orders: not read.

## Sources

1. Intel, How to Build a Gaming PC, https://www.intel.com/content/www/us/en/gaming/resources/how-to-build-a-gaming-pc.html, read 2026-12-28, partial (stored copy) (medium)
2. ASUS, Motherboard Installation Guide, https://dlcdnets.asus.com/pub/ASUS/mb/13MANUAL/E_MB_Installation_Guide_EM_WEB.pdf, read 2026-12-28, partial (medium)
3. ASUS ROG forum, Understanding memory training on AMD AM5 motherboards, https://rog-forum.asus.com/t5/amd-800-series/understanding-memory-training-on-amd-am5-motherboards-q-code-15/td-p/1099400, read 2026-12-28, partial (stored copy), forum post (low)
