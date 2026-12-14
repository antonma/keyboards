# Fact sheet — Alpine STA prototype vs. print template (2026-12-14)

All numbers measured this session. Template = `templates/hersteller/PrintingFiles/korrektur_2026-10-30/DELTASET_Alpine_STA_correction_test_final.pdf` (+ `.ai`, byte-identical) and its source `DELTASET_Alpine_STA_korrigiert.af` (from Tina, 2026-11-02).
Layers in template: 打印 (print artwork incl. colored print area per key), 外框 (outline per key, `key_<…>_kontur`; matches the visible top face of the cap), 图层 1 (rectangular frame per key, slightly larger; most likely the cap footprint/base), 定位孔 (registration holes). In the PDF export 外框 and 图层 1 are EMPTY — they only exist in the .af.
Photos: `templates/hersteller/PrintingFiles/Prototype-Images/IMG_82xx.JPEG`. Overlays/renders: scratchpad (same folder as this file).
Anton's goal: he can fix everything in the file himself. He needs to know what is fixed by the mold and what is not. Every question asks Tina to clarify with the designer.

## Point 0 — Is this really the final print template?
The prototype was compared with DELTASET_Alpine_STA_correction_test_final.pdf. Some deviations cannot be explained by this file. Question: was the prototype printed from exactly this file? If not, please send the file that was actually used.

## Point 1 — Print area shifted against 外框 (CapsLock, "<")
- key_caps_r3 (CapsLock, 1.75u, dark): print area 226.34–246.34 mm (y), neighbours A/S 225.35–245.35 → print area 0.99 mm LOWER than row. 外框 only 0.11 mm lower, 图层 1 top identical to A/S (228.26). Icon follows 外框 (2.78 mm below 外框 top), not the print area. Only key on the board with this.
- key_less_r2 ("< > |"): print area 0.39 mm to the right of 外框 centre (horizontal). No photo.
- Photo IMG_8272 (CapsLock): icon top gap is only ~9 % of visible face height vs 19 % in file (~1.3 mm less space at top).
- Possible explanation: if printing is registered on the print area (打印), the whole print incl. icon lands ~1 mm too high on CapsLock (and 0.39 mm left on "<"). Alternative: intentional for the 1.75u mold — but then 外框 and 图层 1 would also have moved, which they did not.
- Questions: Which layer is the reference for positioning the print (打印, 外框 or 图层 1)? Which of these does the mold define? Why is the CapsLock print area 0.99 mm lower (and "<" 0.39 mm to the right) while 外框 and 图层 1 are on the row?
- Images: p1_template_capslock.png (orange = print area, cyan = 外框, magenta = 图层 1, red = A/S print area top/bottom), overlay_IMG_8272a.png.

## Point 2 — Position of 外框 relative to 图层 1 is not constant within a row
Top of 外框 minus top of 图层 1 (mm, negative = 外框 higher), grouped by STA row:
| Row | Main block | Deviating |
| r6 (F-row) | −1.55 (F1–F11, Esc, Druck, Rollen, Pause, Fancy 1–3) | Einf/Entf/Exit/Empty −1.23; F12 −1.92 |
| r5 | −0.84 | numpad block −0.80; Backspace −0.96 |
| r4 | −0.69 (Q row) | Ü, +, nav, numpad 7–9 −0.61; Bild↑ r4 −1.08; Tab −0.76 |
| r3 | −0.23 (A row) | Ä, Ö, numpad −0.14; nav r3 + # r3 −0.61 |
| r2 | +0.13 (Y row) | nav r2, <, 1u shift −0.24; numpad Enter −0.34 |
| r1 | −0.11 … +0.31 | widely spread |
- Examples with photo: F12 (外框 + legend 0.37 mm higher than F11 and Druck, 图层 1 level; IMG_8275), Numpad Enter (外框 + icon 0.56 mm higher than "3", 图层 1 level; numpad "+" same construction is correct; IMG_8265/8266), Exit key_exit_r6 (外框 0.32 mm lower relative to its base than F1–F11, legend 1.54 mm below 图层 1 top vs 1.23 mm on F11; IMG_8283 shows Exit next to F-row keys).
- Possible explanation: blocks were placed separately by hand in the file; a mold difference is unlikely because same-row keys of the same size differ.
- Questions: Does the mold define where the top face (外框) sits on the base (图层 1) per STA row? If yes, why does it vary by up to 0.4 mm within a row (by block and single keys like F12, Numpad Enter, Bild↑ r4)? Which value per row is correct?
- Images: p2_template_f12.png, p2_template_numpad.png, p2_template_xcandidates_exit.png (Exit, with Entf), photos IMG_8275, IMG_8266, IMG_8283.

## Point 3 — General upward shift of the print on the caps
Legend top gap to top face, file vs photo (mm): Numpad "+" 2.61 → 1.68; CapsLock 2.78 → ~1.3; F12 2.78 → 1.55; chevron 1u 2.78 → ~2.0; pink "#" 2.61 → 1.71; Exit X-icon 2.78 → 2.75 (tile rotated to template orientation; old 2.36 came from the cap lying sideways); pink Shift 1u 19 % → 14 % of face height (IMG_8273, arrow up; ~0.7 mm higher); Numpad Enter 2.78 → 2.6. → most caps print 0.7–1.5 mm higher than the file, Exit and Numpad Enter not, amount varies per cap. Part of it is explained by point 4 (~0.5 mm), the rest not by the file.
- Question: Is the print position shifted upwards in printing (jig/fixture, registration)? Is the offset different per cap/jig?
- Images: overview.png / overlay_IMG_8271a.png, overlay_IMG_8275l.png, overlay_IMG_8279a.png.

## Point 4 — 外框 is larger than the visible flat top face
Pink "# '" cap key_hash_r4: 外框 24.57 × 14.62 mm, visible flat face on photo ~23.5 mm wide (~1 mm less, ~0.5 mm per side). File: "#" 3.71 mm from left 外框 edge, "'" 3.50 mm from right. Photo (inner face edge): 2.74 / 2.74 mm → both ~0.8–1.0 mm closer to the edge, symmetric (no sideways shift).
- Question: Does 外框 describe the flat top face or the face including the edge radius/chamfer? What is the usable printable area per cap size?
- Image: overlay_IMG_8279a.png.

## Point 5 — Print areas in two sizes
Print areas (打印 per key) are either 20.00 mm or 19.13 mm high/wide, mixed across the board (e.g. F3–F12 and F11 19.13 mm, F1/F2/Druck/Rollen/Pause 20.00 mm; Shift-L 44.43 × 19.13). On F11/F12 the base frame 图层 1 extends below the print area (render p2_template_f12.png).
- Question: Which print area size is correct? Does the smaller size leave an unprinted strip at the bottom edge of the cap?

## Point 6 — Top face size differs per STA row (Pos1 r5 vs Exit r6)
key_pos1_r5 (below Exit) looks clearly larger on the prototype than key_exit_r6 (IMG_8283; first named Ende r3 by mistake). In the template both have print area 20.00 × 20.00 mm and 外框 14.67 × 14.62 mm (identical). 外框 sits 0.84 mm above its base on r5, 1.23 mm on r6.
- Possible explanation: different molds per STA row (r6 taller, more inclined top) → flat face appears smaller; light caps look larger than dark ones.
- Question: Do the r5 and r6 molds have different top face sizes? What is the top face size per row, so we can adjust the template?

## Point 7 — Chipping / small defects
- IMG_8281 (X, white top / dark translucent skirt): dark notch at the front-left edge where the white top meets the dark skirt.
- IMG_8282 (Y): several small chips at the bottom edge of the dark skirt, front, mainly right; the white/dark boundary is uneven there.
- IMG_8280 (dark Shift with arrow): light spot on the front edge of the top face, left of centre — possible chip.
- Question: What causes these defects (two-shot molding, deburring, transport)? How will this be avoided in mass production?
- Image: chips.jpg (crops of all three) + originals.

## Point 8 — Legends on bottom-row modifiers shifted left
Template: all centred (1.25u 6.03/6.03 mm, 1u 3.58/3.58 mm; Fn 1u 3.48/3.68). Photos IMG_8285 / IMG_8284, legend centre vs face centre: Strg-L −0.42, Win −0.53, Alt −0.81, pink box icon ~−0.6, Alt 1u −0.12, Fn 1u −0.51, Strg 1u −0.29 mm (negative = left). White reference caps (arrow 1u −0.15, Shift −0.05) are centred. Uncertainty about ±0.25 mm.
- Question: Are the dark and pink caps printed in a separate jig/pass? Is the print position there shifted 0.3–0.6 mm to the left? Please clarify with the designer / printer. (NO request to measure — Anton has the caps.)
- Images: overlay_IMG_8285_h.png, overlay_IMG_8284_h.png.
