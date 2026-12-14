# DELTASET Alpine STA – Questions about the prototype and the print template
# DELTASET Alpine STA – 关于样品和打印模板的问题

## Intro

Hello Tina,

Thank you for the prototype. I received it.
I compared the caps with the print template.
I found some differences. I can fix my file myself.
But I need to know what the mold defines and what it does not define.
Please clarify the points below with your designer. Thank you.

你好 Tina，

谢谢你寄来的样品，我已收到。
我把键帽和打印模板做了对比，发现了一些差异。
我可以自己修改文件。
但我需要知道：哪些是模具决定的，哪些不是。
请和你们的设计师确认以下问题。谢谢。

Layer names used below / 下面使用的图层名称:
- 打印 = print artwork (print area) / 打印图层（印刷区域）
- 外框 = outline (top face) / 外框（顶面轮廓）
- 图层 1 = base frame (cap footprint) / 底部框（键帽底座）

---

## Point 0 – MOST IMPORTANT: Is this really the final print template?
## 第 0 点 – 最重要：这真的是最终的打印模板吗？

**What I see**
I compared the prototype with this file: DELTASET_Alpine_STA_correction_test_final.pdf.
Some differences on the caps cannot be explained by this file.
The points 1 to 8 below show these differences.

**Possible reason**
The prototype may have been printed from another file.

**Questions**
1. Was the prototype printed from exactly this file (DELTASET_Alpine_STA_correction_test_final.pdf)?
2. If not, please send me the file that was actually used.

**问题 / Questions (中文)**
1. 样品是否完全按照这个文件（DELTASET_Alpine_STA_correction_test_final.pdf）打印的？
2. 如果不是，请把实际使用的文件发给我。

Images: none

IMAGES: (none)

---

## Point 1 – Print area shifted against 外框 (CapsLock and "<")
## 第 1 点 – CapsLock 和 "<" 键：打印区域相对 外框 偏移

**What I see**
Key CapsLock (key_caps_r3, 1.75u, dark): the print area (打印) is 226.34–246.34 mm (y).
The neighbour keys A and S are 225.35–245.35 mm.
So the CapsLock print area is 0.99 mm lower than the row.
外框 is only 0.11 mm lower. 图层 1 top is the same as A and S (228.26 mm).
The icon follows 外框 (2.78 mm below 外框 top), not the print area.
On the photo (IMG_8272) the gap above the icon is about 9 % of the face height. In the file it is 19 % (about 1.3 mm less space at the top).
Key "<" (key_less_r2): the print area is 0.39 mm to the right of the 外框 centre.
CapsLock is the only key on the board with this.

**Possible reason**
If the print is positioned by the print area (打印), the whole print lands about 1 mm too high on CapsLock (and 0.39 mm to the left on "<").
Or it is intended for the 1.75u mold. But then 外框 and 图层 1 would also have moved. They did not.

**Questions**
1. Which layer is the reference for positioning the print: 打印, 外框 or 图层 1?
2. Which of these does the mold define?
3. Why is the CapsLock print area 0.99 mm lower than the row, while 外框 and 图层 1 are on the row?
4. Why is the "<" print area 0.39 mm to the right of the 外框 centre?
Please clarify with the designer.

**问题 / Questions (中文)**
1. 打印的定位参考是哪一层：打印、外框 还是 图层 1？
2. 其中哪一层是由模具决定的？
3. 为什么 CapsLock 的打印区域比同一排低 0.99 mm，而 外框 和 图层 1 与同一排对齐？
4. 为什么 "<" 键的打印区域比 外框 中心偏右 0.39 mm？
请和设计师确认。

Images: p1_template_capslock.png (orange = print area, cyan = 外框, magenta = 图层 1, red = A/S print area top/bottom), overlay_IMG_8272a.png

IMAGES: p1_template_capslock.png, overlay_IMG_8272a.png, p3_template_less.png

---

## Point 2 – Position of 外框 on 图层 1 is not constant within a row
## 第 2 点 – 同一排内 外框 相对 图层 1 的位置不一致

**What I see**
I measured the top of 外框 minus the top of 图层 1 (mm; negative = 外框 higher).
Row r6 (F-row): main block −1.55 mm. Einf/Entf/Exit/Empty −1.23 mm. F12 −1.92 mm.
Row r5: main block −0.84 mm. Numpad block −0.80 mm. Backspace −0.96 mm.
Row r4: Q row −0.69 mm. Ü, +, nav, numpad 7–9 −0.61 mm. Bild↑ r4 −1.08 mm. Tab −0.76 mm.
Row r3: A row −0.23 mm. Ä, Ö, numpad −0.14 mm. nav r3 and # r3 −0.61 mm.
Row r2: Y row +0.13 mm. nav r2, "<", 1u shift −0.24 mm. Numpad Enter −0.34 mm.
Row r1: from −0.11 to +0.31 mm (widely spread).
Examples on the photos:
- F12: 外框 and legend are 0.37 mm higher than on F11 and Druck (IMG_8275).
- Numpad Enter: 外框 and icon are 0.56 mm higher than on "3" (IMG_8265, IMG_8266). The numpad "+" has the same construction and is correct.
- Exit (key_exit_r6): 外框 is 0.32 mm lower relative to its base than on F1–F11. The legend is 1.54 mm below the 图层 1 top (F11: 1.23 mm) (IMG_8283).

**Possible reason**
The blocks were probably placed separately by hand in the file.
A mold difference is unlikely, because keys of the same size in the same row differ.

**Questions**
1. Does the mold define where the top face (外框) sits on the base (图层 1) for each STA row?
2. If yes: why does it vary by up to 0.4 mm within a row (by block, and on single keys like F12, Numpad Enter, Bild↑ r4)?
3. Which value is correct for each row?
Please clarify with the designer.

**问题 / Questions (中文)**
1. 模具是否规定了每个 STA 行中顶面（外框）在底座（图层 1）上的位置？
2. 如果是：为什么同一排内最多相差 0.4 mm（按区块不同，以及 F12、小键盘 Enter、Bild↑ r4 等单个键）？
3. 每一排正确的数值是多少？
请和设计师确认。

Images: p2_template_f12.png, p2_template_numpad.png, p2_template_xcandidates_exit.png (Exit, with Entf), photos IMG_8275, IMG_8266, IMG_8283

IMAGES: p2_template_f12.png, p2_template_numpad.png, p2_template_xcandidates_exit.png, IMG_8275.JPEG, IMG_8266.JPEG, IMG_8283.JPEG

---

## Point 3 – General upward shift of the print on the caps
## 第 3 点 – 键帽上的印刷整体向上偏移

**What I see**
I compared the distance from the legend to the top edge of the top face. File value → photo value:
- Numpad "+": 2.61 → 1.68 mm
- CapsLock: 2.78 → about 1.3 mm
- F12: 2.78 → 1.55 mm
- Chevron 1u: 2.78 → about 2.0 mm
- Pink "#": 2.61 → 1.71 mm
- Numpad Enter: 2.78 → 2.6 mm
5 of 6 caps are printed 0.8–1.5 mm higher than in the file. The amount differs per cap.

**Possible reason**
About 0.5 mm is explained by point 4 (the visible top face is smaller than 外框).
The rest is not explained by the file.

**Questions**
1. Is the print position shifted upwards during printing (jig, fixture, registration)?
2. Is the offset different for each cap or each jig?
Please clarify with the designer.

**问题 / Questions (中文)**
1. 印刷时位置是否整体向上偏移（治具、夹具、定位）？
2. 每个键帽或每个治具的偏移量是否不同？
请和设计师确认。

Images: overview.png / overlay_IMG_8271a.png, overlay_IMG_8275l.png, overlay_IMG_8279a.png

IMAGES: overview.png, overlay_IMG_8271a.png, overlay_IMG_8275l.png, overlay_IMG_8279a.png

---

## Point 4 – 外框 is larger than the visible flat top face
## 第 4 点 – 外框 比可见的平整顶面更大

**What I see**
Pink cap "# '" (key_hash_r4): 外框 is 24.57 × 14.62 mm.
On the photo the visible flat face is about 23.5 mm wide. This is about 1 mm less (about 0.5 mm per side).
In the file, "#" is 3.71 mm from the left 外框 edge and "'" is 3.50 mm from the right edge.
On the photo (inner face edge) both are 2.74 mm.
So both legends are about 0.8–1.0 mm closer to the edge. It is symmetric (no sideways shift).

**Possible reason**
外框 may include the edge radius or chamfer of the cap. The flat face is then smaller.

**Questions**
1. Does 外框 describe the flat top face, or the face including the edge radius/chamfer?
2. What is the usable printable area for each cap size?
Please clarify with the designer.

**问题 / Questions (中文)**
1. 外框 表示的是平整的顶面，还是包含边缘圆角/倒角的顶面？
2. 每种键帽尺寸的可用印刷区域是多少？
请和设计师确认。

Images: overlay_IMG_8279a.png

IMAGES: overlay_IMG_8279a.png

---

## Point 5 – Print areas in two sizes
## 第 5 点 – 打印区域有两种尺寸

**What I see**
The print areas (打印 per key) are 20.00 mm or 19.13 mm high/wide. Both sizes are mixed on the board.
19.13 mm: for example F3–F12 (including F11) and Shift-L (44.43 × 19.13 mm).
20.00 mm: for example F1, F2, Druck, Rollen, Pause.
On F11 and F12, the base frame 图层 1 extends below the print area (see p2_template_f12.png).

**Possible reason**
The two sizes may come from different blocks in the file.

**Questions**
1. Which print area size is correct: 20.00 mm or 19.13 mm?
2. Does the smaller size leave an unprinted strip at the bottom edge of the cap?
Please clarify with the designer.

**问题 / Questions (中文)**
1. 哪个打印区域尺寸是正确的：20.00 mm 还是 19.13 mm？
2. 较小的尺寸是否会在键帽底边留下一条未印刷的区域？
请和设计师确认。

Images: p2_template_f12.png

IMAGES: p5_template_sizes.png

---

## Point 6 – Top face size differs per STA row (Ende r3 vs Exit r6)
## 第 6 点 – 不同 STA 行的顶面大小不同（Ende r3 与 Exit r6）

**What I see**
On the prototype, key_ende_r3 looks clearly larger than key_exit_r6 and key_entf_r6 (IMG_8283).
In the template both have the same print area: 20.00 × 20.00 mm.
外框 is also the same: 14.67 × 14.62 mm.
外框 sits 0.61 mm above its base on r3 and 1.23 mm on r6.
Light caps also look larger than dark caps.

**Possible reason**
The molds of the STA rows may be different. Row r6 may be taller with a more inclined top. Then the flat face looks smaller.

**Questions**
1. Do the r3 and r6 molds have different top face sizes?
2. What is the top face size for each row, so that I can adjust the template?
Please clarify with the designer.

**问题 / Questions (中文)**
1. r3 和 r6 的模具顶面大小是否不同？
2. 每一排的顶面大小是多少？这样我可以调整模板。
请和设计师确认。

Images: IMG_8283 (Ende next to Exit and Entf)

IMAGES: p6_template_ende_exit.png, IMG_8283.JPEG

---

## Point 7 – Chipping / small defects
## 第 7 点 – 缺口 / 小瑕疵

**What I see**
- IMG_8281 (X, white top, dark translucent skirt): a dark notch at the front-left edge, where the white top meets the dark skirt.
- IMG_8282 (Y): several small chips at the bottom edge of the dark skirt, at the front, mainly on the right. The white/dark boundary is uneven there.
- IMG_8280 (dark Shift with arrow): a light spot on the front edge of the top face, left of centre. It may be a chip.

**Possible reason**
Two-shot molding, deburring or transport.

**Questions**
1. What causes these defects (two-shot molding, deburring, transport)?
2. How will this be avoided in mass production?
Please clarify with the designer.

**问题 / Questions (中文)**
1. 这些瑕疵的原因是什么（双色注塑、去毛刺、运输）？
2. 批量生产时如何避免？
请和设计师确认。

Images: chips.jpg (crops of all three) and the originals IMG_8281, IMG_8282, IMG_8280

IMAGES: chips.jpg, IMG_8281.JPEG, IMG_8282.JPEG, IMG_8280.JPEG

---

## Point 8 – Legends on bottom-row modifiers shifted left
## 第 8 点 – 最下排修饰键的字符向左偏移

**What I see**
In the template all legends are centred (1.25u: 6.03 / 6.03 mm; 1u: 3.58 / 3.58 mm; Fn 1u: 3.48 / 3.68 mm).
On the photos (IMG_8285, IMG_8284) the legend centre is left of the face centre (negative = left):
Strg-L −0.42 mm, Win −0.53 mm, Alt −0.81 mm, pink box icon about −0.6 mm, Alt 1u −0.12 mm, Fn 1u −0.51 mm, Strg 1u −0.29 mm.
The white reference caps are centred (arrow 1u −0.15 mm, Shift −0.05 mm).
The uncertainty is about ±0.25 mm.

**Possible reason**
The dark and pink caps may be printed in a separate jig or pass.

**Questions**
1. Are the dark and pink caps printed in a separate jig or pass?
2. Is the print position there shifted 0.3–0.6 mm to the left?
Please clarify with the designer or the printer.

**问题 / Questions (中文)**
1. 深色和粉色键帽是否使用单独的治具或单独的印刷工序？
2. 这些键帽的印刷位置是否向左偏移了 0.3–0.6 mm？
请和设计师或印刷师傅确认。

Images: overlay_IMG_8285_h.png, overlay_IMG_8284_h.png

IMAGES: overlay_IMG_8285_h.png, overlay_IMG_8284_h.png

---

## Closing

Please answer point by point (Point 0 first). A short answer for each question is enough.
Please send a short summary at the end.
Thank you very much for your help.

Best regards,
Anton

请逐点回答（先回答第 0 点）。每个问题简短回答即可。
最后请给我一个简短的总结。
非常感谢你的帮助。

此致，
Anton
