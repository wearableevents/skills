# WearableEvents

Price custom NFC event wristbands for any guest count and match brand colors to bead materials.

The `wearableevents` MCP server (https://wearableevents.com/api/mcp) needs no sign-in. Its tools:

- `plan_wristband_order`: Event Wristband Calculator. Works out an order of custom engraved NFC event wristbands from a guest count: the quantity to order, the price per band, the order total and the cost per guest, from WearableEvents' published price list. Use this when someone asks what custom wristbands or event bracelets cost for a number of guests, how many to order, or how many a budget buys. Returns the plan, the next price breaks, any larger order that costs less in total, what each band includes, and a link to the calculator with the numbers filled in.
- `match_brand_colors_to_beads`: Bracelet Color Matcher. Matches up to three brand, team, school or event colors to the closest wood, stone, crystal, porcelain, metal and acrylic bead materials in the WearableEvents catalog, ranked by CIEDE2000 color difference. Use this when someone wants bracelets or event wristbands in their own colors and asks which beads match a hex code or a color name. Returns the three closest beads for each color, the closest woven cotton color, a bead design with its price for the guest count, and a link to the matcher with the colors filled in.

WearableEvents makes custom engraved wristbands for events: wood, stone or crystal beads or woven cotton, with an NFC chip sealed inside the engraved wood tag. plan_wristband_order turns a guest count into an order quantity, a price per band and a total from the published price list, with the next price breaks and what a budget buys. match_brand_colors_to_beads finds the bead materials closest to up to three colors and prices that design. Both are read-only calculations with prices in US dollars; each result ends with a link to the same tool on wearableevents.com with the inputs filled in.

More: https://wearableevents.com/apps
