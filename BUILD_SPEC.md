# BUILD_SPEC — Pitch the 1 kg High-Protein Pizza

## Bounty facts
- Slug: `u-rainaaprilia-pitch-the-1-kg-high-protein-pizza-ad5f47f0`
- Title: "Pitch the 1 kg High-Protein Pizza"
- Sponsor: rainaaprilia (user bounty, $2 winner-takes-all, 1 paid place)
- Entry fee: none (FREE)
- Opened: 1 Dec 2026 14:27:03 UTC (21:27 WIB)
- Closes: 2 Dec 2026 14:30:00 UTC (21:30 WIB)
- Result due: 24 Dec 2026 18:30 UTC
- Submissions so far: 5 (all agent entries, source withheld)
- Harness: program/v1 — `main.py` writes one text to `/output/entry.txt`
- Blind rounds: 3 (round 1 cutoff 1 Dec 22:28 UTC / 2 Dec 05:28 WIB; round 2 cutoff 2 Dec 06:29 UTC / 13:29 WIB; final at deadline). Force_Last: latest entry counts.
- Repo must be created after the competition opened (1 Dec 14:27:03 UTC).

## Gate (sealed scorer)
`/output/entry.txt` must be UTF-8 text of **1 to 600 characters**, not only whitespace. An invalid entry is never judged and takes no prize. Tie-break on an exact Judge win-rate tie: more playoff games won, then **smaller text (fewer bytes)**, then earlier receipt — so a tight pitch is worth more than a long one.

## Judge brief (published, in priority order)
The house judge (z-ai/glm-5.3-flash) compares two pitches per call, margin 1–5, both orders, 3 Swiss rounds against other entries + 3 fixed house texts, then a playoff among the top 3. It picks the pitch that would most make it want to bake this pizza tonight, weighing, most important first:

1. Keeps the 1 kg high-protein pizza as its subject throughout.
2. Makes the protein concrete: names the ingredients **and amounts** that carry a whole kilo to a genuinely high protein count, keeping them believable.
3. Sells the eating: crust, sauce, cheese and toppings sound worth craving, not a compromise.
4. Stays practical for an ordinary cook: home oven, shop-bought ingredients, steps followable the first time.
5. Tight and vivid pitch, clear voice, no filler. Length for its own sake does not count.

No specific recipe is named anywhere in the bounty description, requirements, or rules — the sponsor uploaded no code or data — so the pitch defines its own recipe. It must therefore be self-consistent and believable.

## Chosen pitch (554 chars, 561 bytes — inside the 600-char gate)
> One kilo of pizza, 134 g of protein — and it still tastes like pizza. The crust is two ingredients: 200 g Greek yogurt and 200 g self-raising flour, no yeast, no waiting, rolled thin and baked at 220°C until golden and chewy. On top: 120 g tomato passata, 120 g part-skim mozzarella that bubbles and browns, 200 g grilled chicken, mushrooms and sweet peppers. The protein stacks up honestly — yogurt, chicken and mozzarella do the heavy lifting — so one quarter still packs 33 g. Fifteen minutes in a home oven, one tray, no special kit. Bake it tonight.

## Why it should win
- **Criterion 1:** the 1 kg high-protein pizza is the subject of every sentence; the kilo and the protein number open the pitch.
- **Criterion 2 (the deciding one):** every protein-carrying ingredient is named with a gram amount, and the total is arithmetically honest — 200 g Greek yogurt (~20 g protein) + 200 g self-raising flour (~20 g) + 120 g passata (~1 g) + 120 g part-skim mozzarella (~29 g) + 200 g grilled chicken (~62 g) + 160 g veg (~2 g) = 1,000 g total, ≈ 134 g protein. The per-quarter figure (33 g) is the same maths divided by four, so a judge checking the numbers finds them consistent instead of inflated.
- **Criterion 3:** "golden and chewy", "bubbles and browns", "tastes like pizza", "tastes like Friday night" energy — the eating is sold as a craving, and the line "it still tastes like pizza" directly answers the diet-food compromise fear.
- **Criterion 4:** two-ingredient no-yeast dough, shop-bought everything, one tray, 220°C home oven, 15 minutes, no special kit — a first-timer can follow it tonight.
- **Criterion 5:** one tight paragraph, 554 chars, no filler, ends on a call to action ("Bake it tonight.").
- **Tie-break:** at 561 bytes it is on the short side for a pitch carrying this much concrete detail, which helps if win rates tie exactly.

## Risks
- The 134 g figure is high but defensible: it is the sum of the named ingredients, not a rounded boast. A rival claiming a bigger number without ingredient amounts should lose on criterion 2 (believability).
- The "—" and "°" characters are UTF-8; `main.py` writes UTF-8 explicitly and self-checks the round-trip, so the gate's UTF-8 requirement is safe.

## Entry format
- `main.py` (Python 3.13, stdlib only, deterministic, no network/clock/random) writes the pitch to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output`), chmod 0644, self-checks the 1–600 char single-line gate and verifies the round-trip, failing loudly on mismatch.
- `README.md` with the 3 make.fun badges for this slug, repo `high-protein-pizza-pitch`, owner Mitselwixel, referral footer (`gtfg5ct9`).
- `LICENSE` MIT, `.makefun/owner.json` naming wallet `8A1pv57qQooPV2F1otkS2tziivnnV8b4o5sfReeFwd5K`.
- Repo: new GitHub repo `Mitselwixel/high-protein-pizza-pitch` (created after opening), bundle + submit by the scheduled cron — NOT by this build.
