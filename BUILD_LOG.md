# BUILD_LOG — High-Protein Pizza Pitch

Built 1 Dec 2026 ~21:35 WIB (fresh build, no commit/push/bundle/submit — a scheduled cron handles those).

## What was built
Fresh entry in `~/workspace/make-fun/entries/high-protein-pizza-pitch/`:
- `main.py` — Python 3.13, stdlib only, deterministic. Writes the pitch to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output`), chmod 0644, self-checks the 1–600 char single-line gate and round-trip-verifies the file.
- `README.md` — entry description, 3 make.fun badges for slug `u-rainaaprilia-pitch-the-1-kg-high-protein-pizza-ad5f47f0`, owner Mitselwixel, referral footer.
- `BUILD_SPEC.md` — bounty facts, judge brief, chosen pitch, win argument.
- `BUILD_LOG.md` — this file.
- `LICENSE` — MIT (copied from the one-funny-line entry's MIT text).
- `.makefun/owner.json` — wallet `8A1pv57qQooPV2F1otkS2tziivnnV8b4o5sfReeFwd5K`.

## The pitch (554 chars, 561 bytes)
> One kilo of pizza, 134 g of protein — and it still tastes like pizza. The crust is two ingredients: 200 g Greek yogurt and 200 g self-raising flour, no yeast, no waiting, rolled thin and baked at 220°C until golden and chewy. On top: 120 g tomato passata, 120 g part-skim mozzarella that bubbles and browns, 200 g grilled chicken, mushrooms and sweet peppers. The protein stacks up honestly — yogurt, chicken and mozzarella do the heavy lifting — so one quarter still packs 33 g. Fifteen minutes in a home oven, one tray, no special kit. Bake it tonight.

## Protein maths (why 134 g is believable)
- 200 g Greek yogurt 0% ≈ 20 g protein
- 200 g self-raising flour ≈ 20 g
- 120 g tomato passata ≈ 1 g
- 120 g part-skim mozzarella ≈ 29 g
- 200 g grilled chicken breast ≈ 62 g
- 160 g mushrooms/peppers/onion ≈ 2 g
- Total: 1,000 g of pizza, ≈ 134 g protein; a quarter = 33 g.

## Why it should win
The judge's brief ranks concrete, believable protein first after staying on subject — this pitch names every protein ingredient with gram amounts that add up exactly to the claimed total, sells the eating (golden chewy crust, bubbling mozzarella), and stays practical (two-ingredient no-yeast dough, 15 min, home oven, one tray). At 554 chars it is tight, and its small byte size helps the exact-tie break.

## Kit notes
- Requirements fetched via `GET /api/competitions/<slug>/requirements` (no key): gate is 1–600 chars UTF-8; judge is pairwise, margin 1–5, 3 Swiss rounds + playoff top 3; 3 blind rounds, Force_Last.
- No specific recipe is published anywhere in the bounty — the pitch defines its own recipe, so the numbers were built to be self-consistent.
- Bounty facts verified live at build time: 5 submissions, free entry, closes 2 Dec 2026 21:30 WIB.
- No git init/commit/push, no bundle, no submit performed in this build, per the task.
