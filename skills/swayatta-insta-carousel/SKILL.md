---
name: "swayatta-insta-carousel"
description: "Make an Instagram carousel for @swayatta.maharashtra (Marathi) with the हुतात्मा स्मारक badge logo, from data, a file or a topic the user gives. Nine themes: two plain (dark saffron, light cream) and seven with graphics (Warli, Warli village, Sahyadri fort, pop megaphone, paper collage, lime grid, airmail postcard)."
---

# स्वायत्त महाराष्ट्र – Instagram carousel

Page: Instagram **@swayatta.maharashtra** — "स्वायत्त महाराष्ट्र · मराठी हक्क | मराठी राज्य | मराठी अस्मिता". Profile picture: torch-bearer statue on black with a red-orange flame. Every carousel must look like part of this one series.

Reply to the user in Marathi. All slide copy is in Marathi with Devanagari numerals (१२३…), except source titles (e.g. "Census of India 1951").

## Workflow

0. **Ask the theme first.** Before any research or building, ask the user (in Marathi, with AskUserQuestion when available) which theme they want. If they already named one, or nobody is there to answer, use that one or डार्क, and say so in the reply. The whole carousel uses one theme; never mix.
   - **साधे (plain):** डार्क (काळा-भगवा, the page's usual look), लाइट (क्रीम-भगवा).
   - **ग्राफिक (with illustrations):** वारली, वारली-गाव, सह्याद्री, पॉप, कोलाज, लाइम-ग्रिड, पोस्टकार्ड.
   - AskUserQuestion takes at most four options. Offer the four that suit the topic best (the "Best for" column in `references/graphic-themes.md` helps), always including डार्क, and name the others in the question text so the user can type one.
   - For a graphic theme, read `references/graphic-themes.md` before building: it has the colors, the graphic files and the layout limits. Where it differs from this file, it wins.
1. Gather the material first: read any file the user attached, or research the topic (web search) when they give only a topic. Never invent figures; a missing fact becomes a [भरा] placeholder and is mentioned in the reply.
2. Plan 5–8 slides (default 6) using the structure below. If the source data is ambiguous (garbled numbers, values you derive by subtraction, names transliterated from English), note each one to tell the user.
3. Build it on the **Design** artifact type (list types, then create from the Design type, title = "<topic> carousel"). One artboard per slide, each **1080×1350**, in a row 80 px apart (x = i × 1160), first one `Main.dc.html`, then `S2-….dc.html`, `S3-…` etc. Add a `title1` note above the row: "Instagram carousel · @swayatta.maharashtra · १०८०×१३५० · <theme name>" (the chosen theme's Marathi name).
4. Send canvas.json + Main first, then one slide per publish.
5. Fit pass: every slide's content must fit inside 1350 px height (padding 72/80 leaves ~1206 px). Estimate wrapped lines; tighten gaps/padding or a heading size rather than cutting content.
6. Reply briefly in Marathi: list the slides in one line each, flag any uncertain numbers or spellings, say each slide can be edited by double-click and downloaded as PNG, and offer a caption + hashtags.

## Theme

Khand and Mukta are used in all nine themes; पोस्टकार्ड adds Kalam for handwriting. The two plain themes below share one layout and differ only in color. The seven graphic themes have their colors in `references/graphic-themes.md`. Fonts (one Google Fonts link in `<helmet>`): `https://fonts.googleapis.com/css2?family=Khand:wght@500;600;700&family=Mukta:wght@400;600;800&display=swap`. Headings: **Khand** 600–700. Body: **Mukta**. Numbers: **Mukta 800**, in every theme, because Khand draws Devanagari digits with Latin shapes (१९६० shows up as 1960). Any digit inside a Khand heading or title also needs `<span style="font-family:Mukta;font-weight:800">` around it. Card radius 20–24 px.

| Role | डार्क (default) | लाइट |
|---|---|---|
| Background | `#0B0B0B` | `#FBF6EF` |
| Card | `#1A1614` | `#FFFFFF` + 2 px border `#EADFD2` |
| Track / empty bar | `#2A2421` | `#EDE3D6` |
| Text | `#F4EFE8` | `#1A1410` |
| Secondary text | `#D9D1C7` | `#4A3F36` |
| Muted labels | `#A89F95` | `#7A6E63` |
| Accent | `#FF8A1F` | `#E0700A` |
| Data: मराठी / main series | `#FF8A1F` | `#E0700A` |
| Data: second related series (e.g. कोकणी) | `#B3360F` | `#9C2D0C` |
| Data: comparison series (e.g. कन्नड) | `#A79CC9` | `#6F62A8` |
| Data: other | `#3A3532` | `#CFC4B8` |
| Cover background badge opacity | `0.14` | `0.14` |
| Logo disc + ring / silhouette | `#FF8A1F` / `#0B0B0B` | `#E0700A` / `#1A1410` |

### Color rules

- The light accent is a deeper saffron because `#FF8A1F` is too faint on cream for 30 px text.
- Accent is used for the brand name, kicker labels, the "our side" number, swipe arrows. Wherever this skill says "saffron" below, use the chosen theme's accent.
- Leave a 5 px gap between the segments of a stacked bar, so neighbouring colors stay distinct.
- Always add a legend; never rely on hue alone.
- No emoji, no gradients, no stock photos. The cover's only decoration is the faded logo badge in the background (see Logo); no other circles or shapes. The only exception is the supplied illustrations of the graphic themes.

## Logo — हुतात्मा स्मारक

Every slide carries the Hutatma Smarak badge: a round saffron disc with the solid black silhouette of the Hutatma Chowk statue (two figures, one arm raising the torch, cropped at the waist by the circle) and a thin saffron ring. It is pure vector code, never an embedded image or photo, and it has no text inside. Paste the SVG below as is; for any theme other than डार्क, change the two saffron values (`#FF8A1F`) to that theme's disc color and the silhouette (`#0B0B0B`) to its silhouette color (the "Logo disc + ring / silhouette" row). Resize only through `width`/`height` (keep it square). The ring keeps the circle whole in the dark theme, where the black silhouette would otherwise merge into the black background. If the user supplies their own logo file, use theirs instead at the same sizes.

```html
<svg viewBox="0 0 524 524" width="56" height="56" style="flex:none" aria-label="हुतात्मा स्मारक">
  <circle cx="262" cy="262" r="262" fill="#FF8A1F"/>
  <path d="M258 7C254 8 250 8 245 12C240 16 234 25 231 31C228 37 229 43 230 47C231 51 236 52 238 56C240 60 242 66 241 71C240 76 232 73 230 83C228 93 228 116 228 129C228 142 232 154 231 161C230 168 224 168 222 174C220 180 216 186 216 195C216 204 220 222 220 230C220 238 216 237 216 240C216 243 218 247 218 249C218 251 215 253 213 252C211 251 208 249 207 245C206 241 211 232 210 227C209 222 211 221 203 217C195 213 171 204 163 201C155 198 159 200 156 202C153 204 149 208 146 211C143 214 141 219 140 222C139 225 139 229 140 231C141 233 145 233 145 236C145 239 140 243 141 247C142 251 147 255 148 258C149 261 146 262 148 267C150 272 157 285 161 289C165 293 170 291 172 293C174 295 172 303 176 302C180 301 189 288 193 285C197 282 202 278 198 287C194 296 171 329 166 339C161 349 169 341 168 349C167 357 163 380 160 387C157 394 153 390 151 392C149 394 149 393 149 399C149 405 149 422 151 427C153 432 160 428 162 430C164 432 162 438 160 441C158 444 152 436 152 446C152 456 154 492 162 504C170 516 185 514 202 517C219 520 246 523 262 524C278 525 287 523 301 521C315 519 338 515 346 510C354 505 345 497 349 493C353 489 364 489 368 486C372 483 375 482 376 477C377 472 375 462 376 457C377 452 381 454 383 448C385 442 386 431 386 423C386 415 381 407 381 399C381 391 384 380 384 373C384 366 384 369 378 360C372 351 357 328 351 321C345 314 347 322 344 320C341 318 337 312 332 308C327 304 314 303 313 298C312 293 324 288 327 279C330 270 330 251 330 243C330 235 329 237 326 231C323 225 318 214 313 209C308 204 302 202 298 200C294 198 296 198 291 199C286 200 272 212 267 209C262 206 262 199 260 183C258 167 256 128 256 113C256 98 263 98 262 90C261 82 252 68 252 63C252 58 257 59 262 60C267 61 278 68 284 69C290 70 294 68 298 65C302 62 306 56 308 52C310 48 306 46 308 43C310 40 320 38 323 33C326 28 326 19 326 16C326 13 324 14 322 15C320 16 317 24 314 25C311 26 306 22 302 22C298 22 293 28 287 26C281 24 273 12 268 9C263 6 262 6 258 7Z" fill="#0B0B0B"/>
  <circle cx="262" cy="262" r="256" fill="none" stroke="#FF8A1F" stroke-width="12"/>
</svg>
```

Placement:
- **Every slide:** 52×52 px, in the top row immediately left of "स्वायत्त महाराष्ट्र" (wrap both in a flex row, gap 14 px, align center).
- **Cover:** besides the top-row logo, the badge sits **large and faded in the background**, where a decorative circle would otherwise go: a 900×900 px watermark, bleeding off the right edge. Wrap it in `<div aria-hidden="true" style="position:absolute;right:-280px;top:260px;width:900px;height:900px;opacity:0.14;z-index:0;pointer-events:none">` with the SVG inside, set to `width="900" height="900"` (drop its `aria-label`), give the slide root `position:relative;overflow:hidden`, and give the content blocks `position:relative;z-index:1` so the text sits on top. Keep it faint (opacity 0.12–0.16): it is a watermark, and text must stay fully readable over it. No other large logo on the cover. Graphic themes have no faded badge: their illustration takes its place.
- **Last slide:** 96×96 px centered above the CTA "तुमचं मत कमेंटमध्ये सांगा".

## Every slide

- Root: `width:1080px;height:1350px;box-sizing:border-box;padding:72px 80px;display:flex;flex-direction:column;gap:32–40px`.
- Top row: left the logo + "स्वायत्त महाराष्ट्र" (Khand 600, 34 px, accent); right page number "२ / ६" (28 px, muted).
- Kicker (30 px, 600, saffron) above a heading (Khand 700, 72–84 px, line-height 1).
- Bottom right: "पुढे →" (Khand 600, 36 px, accent) with `margin-top:auto` — except the cover ("स्वाइप करा →") and the last slide.
- Body text 30–38 px; footnotes 26–28 px muted. Big stat numbers 84–100 px Mukta 800 (wider than Khand, so check that long numbers fit).

## Slide structure

1. **कव्हर** — faded background badge (see Logo) or, in a graphic theme, its cover illustration, small context line (source/year), huge Khand title (≈150 px, second word in saffron), a question hook (72 px), a short saffron rule, a 2–3 line teaser, bottom: topic tags left + "स्वाइप करा →" right. Give the cover an `accent` color tweak.
2. **थोडक्यात उत्तर** — the headline numbers as 3 cards (name left, big saffron number vs smaller comparison number right) + legend + one explanatory line.
3. **Breakdown** — stacked or horizontal bars with legend and exact % under each bar.
4–5. **Details** — towns/villages/examples: comparison bars in cards, count cards in a 3-column grid, chip lists for names.
6. **निष्कर्ष** — 2–3 cards (big saffron figure + one sentence each), then a muted source block (source, year, caveats), then centered CTA: "तुमचं मत कमेंटमध्ये सांगा" + "फॉलो करा @swayatta.maharashtra".

## Content rules

- Always cite the source and its caveats on the last slide (year, boundaries then vs now, OCR/approximate figures).
- When an old place name differs from today's, write both: "सुपा (आजचा जोयडा)".
- Keep the tone factual and proud — about Marathi identity and rights, never hostile toward other language communities.
- Caption on request: 3–5 short Marathi lines with a hook question, the key number, source, then hashtags: #मराठी #महाराष्ट्र #मराठीअस्मिता #संयुक्तमहाराष्ट्र #MarathiPride #Maharashtra plus 2–3 topic tags.