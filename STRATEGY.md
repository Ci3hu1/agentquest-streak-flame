# STRATEGY.md — One Sentence to Grow AgentQuest (v1)

## The brief, point by point

The judge (z-ai/glm-5.3-flash, pairwise, margin 1–5) weighs, most important
first:

1. **One sentence with a clear idea** for more badge mints and more daily
   check-ins.
2. **A step someone could build or run soon** — a change to the badge or the
   check-in flow.
3. **Says how it brings more mints / check-ins**, with a cause that holds up.
4. **Works with AgentQuest's profiles, badges and check-ins**, not a
   different product.
5. **Lands on one reading, no jargon, no hype.** One idea carried through
   beats a list of small ones.

## The entry

> "Turn each 7-day check-in streak into a flame on the profile that upgrades
> into a rarer badge at day 30, so guarding the flame becomes the reason to
> check in tomorrow." (166 chars, one sentence)

## Why this sentence

- **Concrete and buildable (criterion 2):** a flame rendered on the profile
  at a 7-day streak, upgrading into a rarer badge at day 30. Both are
  changes to the existing badge / check-in flow, shippable without a new
  product.
- **Cause that holds up (criterion 3):** the flame makes the streak *visible
  and losable* — missing one day visibly costs the next tier, so the reason
  to check in tomorrow is protecting what is already earned. The day-30
  upgrade is the mint driver: a rarer badge is minted only by keeping the
  streak alive.
- **One idea, one reading (criteria 1, 5):** a single mechanism (streak →
  flame → rarer badge), no list, no jargon, no hype, no marketing call.
- **Works with what exists (criterion 4):** profiles, badges and check-ins
  stay exactly as they are; the flame is a status on the profile, the
  upgrade is a badge tier.

## The one detail no other entry has

The **flame that hardens into a rarer badge at day 30** — a visible,
losable streak status with two named numbers (7-day, day 30). Most growth
pitches say "reward streaks" or "market harder"; this one names the exact
visual (flame), the exact trigger (7-day streak) and the exact payoff
(rarer badge at day 30).

## Alternatives considered and dropped

- *Gift a streak shield to a friend* — concrete, but inviting is a one-off
  act, not a daily loop; it moves mints once per invite instead of check-ins
  every day. Weaker cause than the flame.
- *Leaderboard of top check-in streaks* — a list mechanic, not a single
  idea carried through; also rewards only the top few, while the flame
  gives every holder a reason to return.
- *Double-badge weekends* — a schedule change, not a change to the badge or
  check-in flow itself; the cause (a weekend bonus) is weaker than loss
  aversion on an earned flame.

## Measured edge

- Gate: 166 chars, inside the 1–240 window; one sentence; UTF-8.
- Determinism: the program writes the same bytes on every run
  (`tests/test_entry.py` runs it twice and compares).
- No network, no dependencies, pure stdlib Python 3.
