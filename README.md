# WearableEvents for AI assistants

Price custom NFC event wristbands for any guest count and match brand colors to bead materials.

WearableEvents makes custom engraved wristbands for events: wood, stone and crystal beads or woven cotton, each with an NFC chip sealed inside the engraved wood tag. A guest taps the tag with a phone and lands on the event page, the shared photo album or any link the organizer chooses.

This app brings the two questions every organizer asks first into the conversation.

Event Wristband Calculator. Give a guest count and get the order worked out from the published price list: bands to order, price per band, order total, cost per guest and the next price breaks. It spots the order sizes where a few more bands cost less in total (22 beaded bands are $990, 25 are $825), and with a budget it returns the largest order that budget buys ($1,500 buys 62 beaded bands at $24 each). Beaded or woven cotton, from 5 bands to 25,000.

Bracelet Color Matcher. Give up to three brand, team, school or event colors as hex codes or color names and get the closest of 54 single-color bead materials for each one, ranked by the CIEDE2000 color-difference formula: turquoise, sodalite, amazonite, tiger's eye, amethyst, malachite, lava stone, sandalwood, ebony, bamboo, white porcelain, rose gold, gold and silver spacers and more. It also names the closest woven cotton color, builds a bead design from the matches and prices it for the guest count.

Every answer links to the same tool on wearableevents.com with the numbers filled in, and from there to the 3D designer, where the band can be turned, engraved and sent for a free proof. Every band includes engraving on both faces of the wood tag, the NFC chip, a free event page with a shared album and live photo wall, and a proof to approve before paying. No sign-in is needed; both tools are read-only calculations and prices are in US dollars.

## Install

| Assistant | How |
|---|---|
| ChatGPT | Open Plugins and select the + button, then Add custom MCP server. Name it WearableEvents and paste the address below under Connection. Choose No authentication, tick I understand and want to continue, then Create as a plugin.<br>Server address: `https://wearableevents.com/api/mcp` |
| Claude | Open claude.ai/customize/connectors and select Add, then Add custom connector. Paste the address below and select Continue. Choose No sign-in, select Add, then Connect.<br>Server address: `https://wearableevents.com/api/mcp` |
| Claude Code | Add the server: `claude mcp add --transport http wearableevents https://wearableevents.com/api/mcp` |
| Claude Code plugin | Add the marketplace: `claude plugin marketplace add wearableevents/skills`<br>Install the plugin: `claude plugin install wearableevents@wearableevents` |
| Codex | Add the server: `codex mcp add wearableevents --url https://wearableevents.com/api/mcp`<br>Or add the plugin marketplace: `codex plugin marketplace add wearableevents/skills` |
| Cursor and Grok Build | [Add WearableEvents to Cursor](cursor://anysphere.cursor-deeplink/mcp/install?name=wearableevents&config=eyJ1cmwiOiJodHRwczovL3dlYXJhYmxlZXZlbnRzLmNvbS9hcGkvbWNwIn0%3D)<br>.cursor/mcp.json: `{"mcpServers":{"wearableevents":{"url":"https://wearableevents.com/api/mcp"}}}` |
| VS Code | [Add WearableEvents to VS Code](https://vscode.dev/redirect?url=vscode%3Amcp%2Finstall%3F%257B%2522name%2522%253A%2522wearableevents%2522%252C%2522type%2522%253A%2522http%2522%252C%2522url%2522%253A%2522https%253A%252F%252Fwearableevents.com%252Fapi%252Fmcp%2522%257D)<br>.vscode/mcp.json: `{"servers":{"wearableevents":{"type":"http","url":"https://wearableevents.com/api/mcp"}}}` |
| Gemini CLI | Add the server: `gemini mcp add --transport http wearableevents https://wearableevents.com/api/mcp`<br>Or install the extension: `gemini extensions install https://github.com/wearableevents/skills` |
| Skills for any agent | Install the skills: `npx skills add wearableevents/skills` |
| Any MCP client | Server address: `https://wearableevents.com/api/mcp` |

## MCP server

One address, no sign-in: `https://wearableevents.com/api/mcp` (Streamable HTTP).

| Tool | What it does |
|---|---|
| `plan_wristband_order` | Event Wristband Calculator: Works out an order of custom engraved NFC event wristbands from a guest count: the quantity to order, the price per band, the order total and the cost per guest, from WearableEvents' published price list. Use this when someone asks what custom wristbands or event bracelets cost for a number of guests, how many to order, or how many a budget buys. Returns the plan, the next price breaks, any larger order that costs less in total, what each band includes, and a link to the calculator with the numbers filled in. |
| `match_brand_colors_to_beads` | Bracelet Color Matcher: Matches up to three brand, team, school or event colors to the closest wood, stone, crystal, metal and acrylic bead materials in the WearableEvents catalog, ranked by CIEDE2000 color difference. Use this when someone wants bracelets or event wristbands in their own colors and asks which beads match a hex code or a color name. Returns the three closest beads for each color, the closest woven cotton color, a bead design with its price for the guest count, and a link to the matcher with the colors filled in. |

## Skills

| Skill | What it does |
|---|---|
| [event-wristband-planner](skills/event-wristband-planner/SKILL.md) | Plans an order of custom engraved NFC event wristbands: the quantity for a guest count, the price per band, the total, the price breaks, what a budget buys, and the bead materials that match brand colors. Use when someone asks what custom wristbands or event bracelets cost for a number of guests, how many to order, how to stay inside a swag budget, or which beads match their brand, team or school colors. Returns the worked plan with figures from the WearableEvents price list and links to the calculator, the color matcher and the 3D designer. |

## Examples

Real answers from the server (price list of 2026-07-04):

> **How much would custom wristbands cost for a 120-person company retreat?**
> 120 beaded wristbands: $19.50 each, $2,340 total. Next price breaks: 150+ at $19, 200+ at $18, 250+ at $17.

> **I need 22 beaded bracelets for my team offsite. Is it cheaper if I order a few more?**
> 22 beaded wristbands are $45 each, $990 total. Order 25 instead and the total drops to $825 ($33 each): 3 more bands for $165 less.

> **We have $1.5k for conference swag bracelets and 120 attendees. How many woven cotton bands does that buy?**
> A budget of $1,500 buys up to 75 woven cotton bands at $20 each ($1,500).

> **Our brand colors are #00A3E0 and #FFB81C. Which beads would match for event bracelets?**
> Closest beads: Blue Lava and Warm Gold. As a design: Blue Lava with Warm Gold accents on an engraved wood tag. 50 beaded bands in this design: $25 each, $1,250 total.

The same commands work from a terminal:

```bash
python skills/event-wristband-planner/scripts/plan_wristband_order.py --guests 120
python skills/event-wristband-planner/scripts/match_brand_colors_to_beads.py --color_1 "#00A3E0" --color_2 "#FFB81C"
```

## FAQ

**Do I need an account or a key?**
No. The server and the skills work with no sign-in and no key.

**Where do the prices come from?**
From the WearableEvents price list, the same one the pricing page and the 3D designer use. Every answer names the price list date.

**How are colors matched?**
Each color is converted to CIELAB and compared with every bead color by CIEDE2000, the color-difference formula published by the International Commission on Illumination. The closest beads come first.

**Can I order from my assistant?**
Every answer links to the same result on wearableevents.com. From there you design the band in 3D, send it to the team, approve a free proof and then pay.

**What does every band include?**
Laser engraving on both faces of the wood tag, an NFC chip sealed inside the wood tag, a free event page with a shared photo album and a live photo wall, and a proof to approve before you pay.

## What this sends where

The skills and the server contact one domain, `wearableevents.com`.

| What runs | Sends | To |
|---|---|---|
| `plan_wristband_order` | Guest count, band style, number of bead types, spare bands, budget | `https://wearableevents.com/api/mcp` |
| `match_brand_colors_to_beads` | Up to three colors and a guest count | `https://wearableevents.com/api/mcp` |

Nothing else is sent: no files, no account details, no conversation text. WearableEvents does not store those values. Each request is logged as a time, the tool called, whether it succeeded, how long it took, the kind of assistant, the country and a one-way fingerprint of the network address that changes every day. Details: https://wearableevents.com/privacy#assistants

## Links

- Install guide: https://wearableevents.com/apps
- Website: https://wearableevents.com/
- Privacy: https://wearableevents.com/privacy
- Terms: https://wearableevents.com/terms
- Support: https://wearableevents.com/contact

## Development

```bash
python tools/validate_repo.py            # manifests, skills and file names
python evals/run_evals.py --check        # the eval cases are complete
DISABLE_TELEMETRY=1 npx skills add . --list
claude plugin validate .
```

Contributions are welcome: see [CONTRIBUTING.md](CONTRIBUTING.md). Security reports: [SECURITY.md](SECURITY.md).

## License

MIT, see [LICENSE](LICENSE).
