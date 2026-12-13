# WearableEvents plugin for Claude

Price custom NFC event wristbands for any guest count and match brand colors to bead materials, right in the conversation.

WearableEvents makes custom engraved wristbands for events: wood, stone and crystal beads or woven cotton, each with an NFC chip sealed inside the engraved wood tag. A guest taps the wood tag with a phone and lands on the event page, the shared photo album or any link the organizer chooses.

## What it adds

- **The WearableEvents MCP server**, `https://wearableevents.com/api/mcp` (Streamable HTTP). No sign-in and no key; both tools are read-only calculations with prices in US dollars.
  - `plan_wristband_order` (Event Wristband Calculator): the order quantity for a guest count, the price per band, the total, the next price breaks, any larger order that costs less in total, and what a budget buys.
  - `match_brand_colors_to_beads` (Bracelet Color Matcher): the closest bead materials for up to three brand, team, school or event colors, the closest woven cotton color, and the design priced for the guest count.
- **The event-wristband-planner skill**, which turns a request such as "custom wristbands for a 120-person retreat" into a worked plan from those two tools.

Every answer links to the same result on wearableevents.com with the numbers filled in, and from there to the 3D designer, where the band can be turned, engraved and sent for a free proof.

## Install

Add WearableEvents from the Claude plugin directory on claude.ai. Claude Code loads it from the same account.

To connect the server alone, add a custom connector with the address `https://wearableevents.com/api/mcp` and no sign-in.

## What this sends where

| Tool | Sends | To |
|---|---|---|
| `plan_wristband_order` | Guest count, band style, number of bead types, spare bands, budget | `https://wearableevents.com/api/mcp` |
| `match_brand_colors_to_beads` | Up to three colors and a guest count | `https://wearableevents.com/api/mcp` |

Nothing else is sent: no files, no account details, no conversation text. Details: https://wearableevents.com/privacy#assistants

## Links

- Install guide: https://wearableevents.com/apps
- Website: https://wearableevents.com/
- Privacy: https://wearableevents.com/privacy
- Terms: https://wearableevents.com/terms
- Support: https://wearableevents.com/contact

## License

MIT, see [LICENSE](LICENSE).
