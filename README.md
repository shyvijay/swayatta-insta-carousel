<p align="center">
  <img src="docs/images/logo-dark.svg" width="140" alt="हुतात्मा स्मारक badge">
</p>

<h1 align="center">swayatta-insta-carousel</h1>

<p align="center">
  A Claude skill that makes Marathi Instagram carousels for
  <a href="https://www.instagram.com/swayatta.maharashtra/">@swayatta.maharashtra</a>
  — स्वायत्त महाराष्ट्र · मराठी हक्क | मराठी राज्य | मराठी अस्मिता
</p>

---

> **मराठीत थोडक्यात:** हा Claude साठीचा एक "skill" आहे. तुम्ही विषय, आकडेवारी किंवा फाइल दिलीत की Claude
> @swayatta.maharashtra पेजच्या शैलीत (हुतात्मा स्मारक लोगो, ९ थीम) ५–८ स्लाइड्सचा
> मराठी Instagram कॅरोसेल तयार करतो — स्रोतासह, कोणताही आकडा न रचता.

## What it does

Give Claude a topic, a dataset or a file, and it builds a ready-to-post **1080×1350** Instagram carousel that looks like part of one consistent series:

- **All copy in Marathi**, with Devanagari numerals (१, २, ३…); source titles stay in their original language.
- **Nine themes** — two plain and seven with illustrations. Claude asks which one before it starts.
- **Hutatma Smarak badge** on every slide, drawn as pure vector code (no image files), plus a faded watermark on the cover.
- **Fixed 5–8 slide structure** — cover with a question hook → short answer → breakdown → details → conclusion with source and call to action.
- **No invented figures.** Missing facts become `[भरा]` placeholders, and ambiguous numbers or spellings are flagged in the reply.
- Optional **caption + hashtags** in Marathi.

## Themes

<p>
  <img src="docs/images/themes.png" alt="Covers of all nine themes">
</p>

| Theme | Look | Best for |
|---|---|---|
| डार्क | black and saffron, the page's default | anything |
| लाइट | cream and saffron | data, long text |
| वारली | tarpa circle dance, triangle borders | folk life, Adivasi topics |
| वारली-गाव | village scene around a blank flag, full frame | questions to the public |
| सह्याद्री | fort, sunrise, hills | history, places |
| पॉप | megaphone, speech bubble, dots | rights, demands |
| कोलाज | torn paper, tape, statue cutout | archive stories |
| लाइम-ग्रिड | large "म", grid, barcode | data, explainers |
| पोस्टकार्ड | airmail border, stamps, handwritten letters | comparing places |

The Warli themes are inspired by a living Adivasi art form. Please use them respectfully and credit the style.

### Plain theme palettes

<p>
  <img src="docs/images/palette-dark.svg" alt="Dark palette">
</p>
<p>
  <img src="docs/images/palette-light.svg" alt="Light palette">
</p>

| | Dark logo | Light logo |
|---|---|---|
| Badge | <img src="docs/images/logo-dark.svg" width="72"> | <img src="docs/images/logo-light.svg" width="72"> |

Fonts: **Khand** (headings), **Mukta** (body and numbers) and **Kalam** (postcard letters), loaded from Google Fonts.

## Slide structure

| # | Slide | Contents |
|---|---|---|
| 1 | कव्हर (Cover) | Context line, huge title, question hook, teaser, tags, "स्वाइप करा →", faded badge watermark |
| 2 | थोडक्यात उत्तर (Short answer) | 3 headline-number cards + legend |
| 3 | Breakdown | Stacked / horizontal bars with exact % |
| 4–5 | Details | Comparison bars, count grids, name chips |
| last | निष्कर्ष (Conclusion) | 2–3 key-figure cards, source & caveats, CTA "तुमचं मत कमेंटमध्ये सांगा" |

Full design rules (colors, sizes, spacing, logo placement) are in [`skills/swayatta-insta-carousel/SKILL.md`](skills/swayatta-insta-carousel/SKILL.md).

## Installation

See [docs/INSTALL.md](docs/INSTALL.md) for step-by-step instructions. In short:

**Claude (claude.ai / desktop / mobile)**
1. Download this repo as a ZIP, or zip just the `skills/swayatta-insta-carousel` folder.
2. In Claude, go to **Settings → Capabilities → Skills** and upload the zip.

**Claude Code** — as a plugin:
```
/plugin marketplace add shyvijay/swayatta-insta-carousel
/plugin install swayatta-insta-carousel@swayatta-insta-carousel
```
or copy the folder by hand:
```bash
git clone https://github.com/shyvijay/swayatta-insta-carousel.git
cp -r swayatta-insta-carousel/skills/swayatta-insta-carousel ~/.claude/skills/
```

## Usage

Just ask in Marathi or English. Examples:

```
१९५१ च्या जनगणनेनुसार बेळगाव-कारवार भागातील मराठी भाषिकांवर कॅरोसेल बनव.
```
```
Make a carousel from the attached CSV on Marathi-medium school enrolment, light theme.
```
```
मुंबईतील मराठी टक्केवारी १९६१ ते २०११ — ६ स्लाइड्स, डार्क थीम, आणि कॅप्शन पण दे.
```

Claude will:
1. Ask the theme if you didn't say.
2. Read your file or research the topic.
3. Build the slides and tell you about any uncertain numbers or spellings.
4. Offer a caption with hashtags.

## Requirements & notes

- The skill is written for Claude's **Design** artifact type (an editable canvas where each slide can be double-clicked to edit and exported as PNG). Where that type isn't available (e.g. plain Claude Code or the API), Claude will fall back to building each slide as HTML, which you can screenshot or export yourself.
- Web search should be enabled if you want Claude to research a topic on its own.
- Content guideline built into the skill: factual and proud about Marathi identity and rights, never hostile toward other language communities. Every carousel cites its source and caveats.

## Repository layout

```
.
├── .claude-plugin/
│   ├── marketplace.json      # lets Claude Code install this repo as a plugin
│   └── plugin.json
├── skills/
│   └── swayatta-insta-carousel/
│       ├── SKILL.md          # the skill itself
│       ├── references/       # colors and layout limits of the graphic themes
│       ├── assets/graphics/  # background artwork (SVG)
│       └── scripts/          # building blocks for the postcard theme
├── docs/
│   ├── INSTALL.md
│   └── images/               # logo + palette previews used in this README
├── CHANGELOG.md
├── LICENSE
└── README.md
```

## Contributing

Issues and pull requests are welcome — for example new slide layouts, better chart patterns, or fixes to the theme. Please keep the visual identity (badge, saffron accent, Khand/Mukta fonts) consistent so every post still looks like one series.

## License

[MIT](LICENSE) © 2026 shyvijay
