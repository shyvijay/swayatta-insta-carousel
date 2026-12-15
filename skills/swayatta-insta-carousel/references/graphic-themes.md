# Graphic themes

Seven themes with original vector artwork. Everything in SKILL.md (logo, top row, slide structure, sources, content rules) still applies; this file gives the colors, the graphics and the layout limits.

| Theme | File prefix | Graphics | Best for |
|---|---|---|---|
| वारली | `warli` | tarpa circle dance, sun, triangle borders | villages, folk life, Adivasi topics |
| वारली-गाव | `warli-gaon` | village scene: dancers around a blank flag, hut, tree, sun, full border | questions to the public, village topics |
| सह्याद्री | `sahyadri` | fort with saffron flag, sunrise, hills | history, forts, places |
| पॉप | `pop` | megaphone, speech bubble, dots | rights, demands, calls to action |
| कोलाज | `collage` | torn paper, tape, statue cutout | संयुक्त महाराष्ट्र, archive stories |
| लाइम-ग्रिड | `lime-grid` | large "म", grid, barcode lines | data, census, explainers |
| पोस्टकार्ड | none, see [its section](#पोस्टकार्ड) | airmail border, perforated stamps, postmarks, handwritten letters | comparing places, letters, gentle takes on heated topics |

## Colors

पोस्टकार्ड and वारली-गाव have their colors in their own sections below.

| Role | वारली | सह्याद्री | पॉप | कोलाज | लाइम-ग्रिड |
|---|---|---|---|---|---|
| Background | `#8A3A20` | `#1D1B3A` | `#FFDD2E` | `#EBDFC8` | `#0B0E0C` |
| Card | `#74301A` | `#2A2750` | `#FFFFFF` | `#FFFDF7` | `#171C19` |
| Card border | `2px solid #B56A4C` | none | `6px solid #111` | none | `2px solid #2F3A33` |
| Track / empty bar | `#5A2210` | `#141230` | `#E9E9E9` | `#E3D7C0` | `#28302B` |
| Text | `#FFF6E6` | `#FFF1DC` | `#111111` | `#1B1B1B` | `#F3FFF0` |
| Secondary text | `#FBE3CF` | `#E6D6DC` | `#222222` | `#3E372C` | `#CBD6CC` |
| Muted labels | `#EBC3AA` | `#B5A9C6` | `#4A4200` | `#6B5E49` | `#93A197` |
| Accent; data: main series | `#FFD27A` | `#FFB24D` | `#2454FF` | `#BF3A14` | `#C8FF3E` |
| Data: second related series | `#F08A4B` | `#F9663C` | `#FF3B30` | `#E0A526` | `#2FB67C` |
| Data: comparison series | `#FFFFFF` | `#8FD3E8` | `#111111` | `#1F4E5F` | `#FFFFFF` |
| Data: other | `#B98468` | `#6A6390` | `#9A9A9A` | `#B5A88F` | `#5C6A60` |
| Logo disc + ring | `#FFF6E6` | `#FFB24D` | `#2454FF` | `#BF3A14` | `#C8FF3E` |
| Logo silhouette | `#8A3A20` | `#1D1B3A` | `#FFFFFF` | `#1B1B1B` | `#0B0E0C` |

Corners and shadows: पॉप and कोलाज use square corners (radius 0); the others keep 22 px. पॉप cards have `box-shadow:10px 10px 0 #111`; कोलाज cards have `box-shadow:4px 8px 18px rgba(60,40,10,.18)`.

## Graphic files

In `assets/graphics/`, each a complete 1080×1350 background layer:

- `<prefix>-cover.svg`: cover slide only.
- `<prefix>-band.svg`: every other slide, including the last. It decorates the bottom edge (लाइम-ग्रिड also has the grid, वारली the top border).

Paste the whole SVG inline as the **first child** of the slide root, then put all content in one wrapper above it:

```html
<div style="position:relative;overflow:hidden;width:1080px;height:1350px;background:BG;color:TEXT;font-family:Mukta">
  <!-- SVG file contents here -->
  <div style="position:absolute;inset:0;box-sizing:border-box;padding:72px 80px;display:flex;flex-direction:column;gap:26px">…</div>
</div>
```

Insert the files with a script or shell command instead of retyping them: they are up to 35 KB, and a retyped path breaks the drawing. Inline them rather than linking, so a downloaded PNG always includes them.

## Layout limits

The illustrations occupy fixed areas, so text has to stay out of them:

- **Cover:** context line, title and hook must end above **y = 715**. Title 152 px / line-height .98 on at most two lines, hook 56 px on at most two lines. Skip the saffron rule and the teaser, which do not fit; the hook does that job. If the title needs three lines, reduce it to about 105 px. Place the tags + "स्वाइप करा →" row absolutely, `bottom:50px;left:80px;right:80px`.
- **Other slides:** everything, including "पुढे →" or the CTA, must end above **y = 1120**. The band fills the rest. That is about 1050 px of content height, less than in the plain themes, so plan one card fewer rather than shrinking text. Place "पुढे →" directly after the content, not with `margin-top:auto`.

## Changing the words in a graphic

Two covers contain a word as live SVG text: पॉप says "मराठी!" in the speech bubble and कोलाज says "अस्मिता" on the blue paper. Change it to suit the topic, up to about 7 letters so that it fits.

Do not recolor or redraw the illustrations. If the topic needs a different picture, tell the user and offer to draw one in the same style. Warli is a living Adivasi art form, so use that theme respectfully and not as decoration for an unrelated joke or attack.

## वारली-गाव

A richer Warli theme with a frame on all four sides. Same rules as वारली, with these differences.

| Role | Color |
|---|---|
| Background | `#7A2A14` |
| Card / card border | `#5A1B0B` / `2px solid #B56A4C` |
| Text / secondary / muted | `#FFF3DF` / `#FBE3CF` / `#F3D3BC` |
| Accent; data: main series | `#FFC24B` |
| Data: second series | `#FF8A2B` |
| Logo disc / silhouette | `#FFF3DF` / `#7A2A14` |

- Content wrapper padding is `88px 92px`, because the frame takes 58 px on each side.
- **Cover:** text must end above **y = 540**. Title 146 px on two lines. Tags and "स्वाइप करा →" go at `bottom:68px;left:92px;right:92px`.
- **Other slides:** content must end above **y = 1000**.
- The flag on the cover holds a "?" as live SVG text. Change it to another single character when the topic calls for it.
- Credit the style in the caption: "वारली चित्रशैलीवरून प्रेरित".

## पोस्टकार्ड

Slides look like airmail letters. There is no background file: `scripts/postcard.py` returns the pieces as HTML strings.

| Function | What it makes |
|---|---|
| `frame(content)` | the whole slide: striped border and pale blue sheet. It replaces the wrapper described above |
| `stamp(picture, w, h, left, right, rot)` | a perforated stamp around a picture of w × h px, with two labels |
| `blank_stamp(w, h)` | the picture for an empty stamp with a "?" |
| `postmark(line1, line2, position)` | a cancellation mark, placed absolutely in a `position:relative` parent |
| `letter(text, signature)` | a handwritten note on ruled lines |

| Role | Color |
|---|---|
| Sheet / text / muted | `#E2ECF3` / `#14212B` / `#48555F` |
| Accent, brand name, arrows | `#C42B1C` |
| Kickers, second accent | `#17479E` |
| Logo disc / silhouette | `#C42B1C` / `#FFFFFF` |

- Add Kalam to the fonts link: `family=Kalam:wght@400;700`. Use it only inside letters.
- Boxes are square, with a 4 px outline in red or blue and no fill.
- Content height is about 1190 px. Push the last row ("पुढे →") down with `margin-top:auto`.
- Tilt stamps by 1 to 5 degrees and keep postmarks off the stamp labels.
- Letters are written by places or ideas, never by real people. Say on the last slide that they are imagined: "पत्रं कल्पित आहेत."
- Flags on stamps must match the official description. If a flag is simplified or an older version, say so on the slide.
