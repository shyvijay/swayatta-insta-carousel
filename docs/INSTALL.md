# Installing swayatta-insta-carousel

## 1. Claude (claude.ai, desktop or mobile app)

1. Make a zip that contains the skill folder:
   - Download this repository (**Code → Download ZIP**), unzip it, then zip only the folder `skills/swayatta-insta-carousel`
     so that `SKILL.md` sits directly inside it, or
   - grab the `.zip` attached to the latest [release](../../releases), if there is one.
2. Open Claude → **Settings → Capabilities** and make sure **Skills** (and Code execution / file creation, if shown) are turned on.
3. Under **Skills**, choose **Upload skill** and pick the zip.
4. Start a new chat and try: `मराठी शाळांच्या संख्येवर एक कॅरोसेल बनव.`

> Team / Enterprise plans: an organization owner may need to allow custom skills first.

## 2. Claude Code — as a plugin (recommended)

```
/plugin marketplace add shyvijay/swayatta-insta-carousel
/plugin install swayatta-insta-carousel@swayatta-insta-carousel
```

Update later with `/plugin marketplace update swayatta-insta-carousel`.

## 3. Claude Code — by hand

Personal (all projects):
```bash
git clone https://github.com/shyvijay/swayatta-insta-carousel.git
mkdir -p ~/.claude/skills
cp -r swayatta-insta-carousel/skills/swayatta-insta-carousel ~/.claude/skills/
```

One project only: copy the folder into `<project>/.claude/skills/` instead.

## 4. Claude API (Agent Skills)

Upload the `skills/swayatta-insta-carousel` folder through the Skills API and attach it to your requests as described in the
[Agent Skills documentation](https://docs.claude.com/en/docs/agents-and-tools/agent-skills/overview).

## Checking it works

Ask Claude something like *"Make an Instagram carousel for swayatta.maharashtra about Marathi speakers in Belagavi"*.
It should first ask you to pick **डार्क** or **लाइट**, then build 1080×1350 slides with the हुतात्मा स्मारक badge.

## Troubleshooting

| Problem | Fix |
|---|---|
| Claude doesn't use the skill | Mention "carousel" and "swayatta" in the request, or check the skill is enabled in Settings. |
| Slides come out as plain HTML instead of an editable canvas | The Design artifact type isn't available in that app/plan; the HTML slides can still be screenshotted at 1080×1350. |
| Marathi text shows boxes | The Khand/Mukta Google Fonts couldn't load; check your network or open the slide in a browser. |
| Numbers look wrong | The skill never invents figures; check the `[भरा]` placeholders and the flagged values in Claude's reply. |
