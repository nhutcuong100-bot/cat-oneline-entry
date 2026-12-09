# Decision note — Describe Your Cat in One Line
Bounty: u-jackxyz72-describe-your-cat-in-one-line-96d0b02e (tier 3, $2, deadline 07:25 +07 10/12)
Judge criteria order (kit): describes a cat > specificity > real observed behaviour > humour from truth > single-line form ≤200 chars.

## Variants (all fresh writing, ≤200 chars, one line)
- A — crime-confession (120 chars): "Miso, a one-eared tabby, steals only the left sock from every pair, then guards the pile under the bed like rent is due."
- B — looks-plus-habit (106 chars): "Ginger, half-blind in one eye, headbutts the fridge at 6 a.m. sharp until someone opens the cheese drawer."
- C — owner-vs-cat voice (121 chars): "My cat has never caught a mouse but files a formal complaint — sitting on my keyboard — every time I eat without sharing."

## Internal panel (pairwise, kit criteria in order)
- A vs B: A wins, margin 2. Both carry one exact detail, but A carries two (one-eared AND left-sock-only rule) against B's single habit; "like rent is due" is humour from the cat's own logic.
- A vs C: A wins, margin 3. Keyboard-sitting is a stock cat cliché and "never caught a mouse" is generic; A names a specific crime with a specific victim object.
- B vs C: B wins, margin 3. Exact time (6 a.m.), place (fridge) and object (cheese drawer) beat a generic complaint.
- Record: A 2-0, B 1-1, C 0-2. Winner: A.

## Why A wins
Specificity first: the left-sock-only rule is a detail no other cat could wear, and it is a crime, not a trait. Real behaviour: stealing and hoarding socks is observed cat behaviour. Humour: guarding the pile "like rent is due" turns the crime into the cat's own moral economy. 120 chars, one line, UTF-8.

## Duplicate check
`makefun rounds <slug>` (07:38 +07 09/12): blind rounds — the board shows only entries neighbouring my own, and I have no entry yet, so no other entrant text was visible to compare against. The chosen line is fresh writing; it copies no kit example, no house text, and no entrant text seen. Re-check at submit time via the parent's pre-submit gate.

## Build
- main.py writes exactly the chosen line to /output/entry.txt (verified locally, see verify below).
- Repo: https://github.com/nhutcuong100-bot/cat-oneline-entry
- `makefun init` beacon root anchor: 898f2c2720eedeb4a4039d3173aae679cb300fb5 (drand round 34657779).
- DO NOT bundle/check/submit — parent does that after handoff.
