# Images for the question PDF (folder: scratchpad/tina_pdf/img/)

Colour code in all template renders: orange = print area (打印), cyan = top-face outline (外框), magenta = base frame (图层 1). 外框 and 图层 1 are empty in the PDF export; they are drawn from their .af coordinates (stated in each caption bar).

| File | Size (px) | Used in | Caption |
|---|---|---|---|
| p1_template_capslock.png | 1308x~580 | Point 1 | CapsLock (1.75u) next to A and S: the print area is 0.99 mm lower than the row (red lines); 外框 and 图层 1 are on the row. |
| overlay_IMG_8272a.png | 814x474 | Point 1 | Photo of the CapsLock prototype with the measured top face (green) and the icon bounding box: top gap 1.31 mm (9 % of the face), file 2.78 mm. |
| p3_template_less.png | 1355x673 | Point 1 (not named in the text IMAGES line) | Key "< > |" between Ende and Shift: the print area centre is 0.39 mm right of the 外框 centre. |
| p2_template_f12.png | ~1190x590 | Points 2, 5 | F11, F12, Druck: F12 外框 and legend sit higher than F11; the print areas are 19.13 mm (F11, F12) and 20.00 mm (Druck); 图层 1 reaches below the print area. |
| p2_template_numpad.png | ~740x920 | Point 2 | Numpad "3" and Numpad Enter: on Enter 外框 sits 0.56 mm higher than on "3". |
| p2_template_xcandidates_exit.png | ~742x590 | Point 2 | Entf (left) and Exit (right): 外框 sits at a different height relative to 图层 1. |
| p5_template_sizes.png | 1513x694 | Point 5 (new) | F10, F11, F12 have a 19.13 mm print area, Druck has 20.00 mm. |
| p6_template_pos1_exit.png | 850x688 | Point 6 | Pos1 (row 5) and Exit (row 6) at the same scale: identical print area (20.00 mm) and 外框 (14.67 x 14.62 mm), but 外框 sits 0.84 mm vs 1.23 mm above the base frame. |
| IMG_8275.JPEG | 880x530 | Point 2 | Prototype F12 (left) and Exit X-icon (right), photo crop. |
| IMG_8266.JPEG | 420x820 | Point 2 | Prototype Numpad Enter, rotated 90 deg counter-clockwise from the original so that the icon reads as in the template. |
| IMG_8283.JPEG | 1536x1500 | Points 2, 6 | Prototype keys on the board: Exit (dark, X icon, top) and Pos1 (white, below it) next to the Entf and red keys; the Pos1 top face looks larger. |
| overview.png | 1600x679 | Point 3 | Overview of the measured caps with legend-to-top-face distances in mm. IMG_8273 (pink Shift) is rotated so that the arrow points up; the X cap (IMG_8275, right) is rotated to match the template orientation. |
| overlay_IMG_8271a.png | 401x774 | Point 3 | Numpad "+": legend top gap 1.68 mm (file 2.61 mm). |
| overlay_IMG_8275l.png | 462x447 | Point 3 | F12: legend top gap 1.55 mm (file 2.78 mm). |
| overlay_IMG_8279a.png | 813x559 | Points 3, 4 | Pink "# '" cap: inner face edge vs print; # 2.62 mm from the left edge, ' 2.62 mm from the right edge; 外框 is about 1 mm wider than the flat face. |
| chips.jpg | 1600x546 | Point 7 | Crops of the three chip locations (X, Y, dark Shift). |
| IMG_8281.JPEG | 750x700 | Point 7 | X cap: dark notch at the front-left edge between the white top and the dark skirt (crop of the original). |
| IMG_8282.JPEG | 1050x870 | Point 7 | Y cap: small chips along the bottom edge of the dark skirt (crop of the original). |
| IMG_8280.JPEG | 1536x730 | Point 7 | Dark Shift with arrow: light spot on the front edge of the top face (crop of the original). |
| overlay_IMG_8285_h.png | 1600x796 | Point 8 | Bottom row Strg-L, Win, Alt: legend centre (yellow) vs face centre (cyan), offsets -10, -13, -20 px (-0.4 to -0.8 mm). Pink box icon and the Y/<> caps above. |
| overlay_IMG_8284_h.png | 1600x640 | Point 8 | AltGr, Fn, Strg-R, white arrow reference and Shift: offsets -3 to -12 px, reference and Shift centred. |

Notes
- All files are at most 1600 px on the long side. Photo originals were cropped to the relevant caps with margin; none are retouched.
- Text file names use `.JPEG` for the photos; the files are saved with exactly these names.
- p3_template_less.png is not in any `IMAGES:` line of tina_questions_text.md (Point 1 lists p1_template_capslock.png and overlay_IMG_8272a.png). p5_template_sizes.png (Point 5) and p6_template_pos1_exit.png (Point 6) are not listed either (Point 5 lists p2_template_f12.png, Point 6 lists IMG_8283.JPEG).
- overlay_IMG_8271a/8272a/8275l/8279a have their original small sizes (400-815 px), no upscaling.
- Source of the render script: scratchpad/tina_pdf/render.py (template renders), photos.py, fixp2.py.
