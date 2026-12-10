# STRATEGY.md — One Sentence to Grow AgentQuest (v2)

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

## The entry (v2)

> "Dim the profile flame for 24 hours after one missed check-in instead of
> resetting the streak, so holders check in tomorrow to keep their flame
> alive." (149 chars, one sentence)

## How it differs from v1

- **v1** (round 1, rank 1177/3731, blind): "Turn each 7-day check-in streak
  into a flame on the profile that mints a rarer badge at day 30, so
  guarding the flame becomes the reason to check in tomorrow." It builds
  the flame up: streak → flame → rarer badge at day 30.
- **v2** keeps the flame but changes what happens on failure: instead of
  the streak resetting to zero on one missed day, the flame only dims for
  24 hours. The holder gets a visible, time-boxed second chance. The
  mechanism is forgiveness, not a new reward tier — a different lever on
  the same flame.

## Why this sentence

- **Concrete and buildable (criterion 2):** dimming a profile flame for 24
  hours after a missed check-in is a small change to the existing badge /
  check-in flow — a flame state (bright / dimmed) with a 24-hour timer,
  no new product, no new badge type.
- **Cause that holds up (criterion 3):** a full reset punishes one miss by
  deleting weeks of progress, which is the moment holders quit the loop
  entirely. A dimmed flame does the opposite: the loss is visible and
  reversible, and the only way to restore it is to check in tomorrow.
  That converts the day after a miss — the highest-churn day — into a
  check-in. Streaks that survive one miss also live longer, so more of
  them reach the day-30 badge upgrade: more check-ins now, more mints
  later.
- **One idea, one reading (criteria 1, 5):** a single mechanism (miss →
  dim 24h → check in tomorrow to restore), no list, no jargon, no hype,
  no marketing call. The punchline is the last word: keeping the flame
  alive is the reason to return.
- **Works with what exists (criterion 4):** profiles, badges and check-ins
  stay exactly as they are; the flame is a status on the profile, the
  24-hour dim is a timer on that status.

## The one detail no other entry has

The **flame that dims for exactly 24 hours instead of resetting** — a
named, time-boxed act of forgiveness (24 hours, one missed check-in).
Most growth pitches add rewards or punishments; this one names the exact
opposite of a reset and the exact window in which the holder can undo it.

## Twist (R5)

The twist is the reversal of the expected punishment: every streak system
resets on a miss, and the sentence refuses the reset. The surprise is
that the penalty is a dimmer, not a death — and the dimmer itself is the
retention hook.

## Alternatives considered and dropped

- *Grant one free "streak shield" per month* — also forgiving, but a
  consumable shield is a new inventory item, not a change to the flame /
  check-in flow itself; the dimming needs no new object and is visible
  every day.
- *Halve the streak instead of resetting it* — a softer punishment, but
  halving is invisible (a number drops) where dimming is visible on the
  profile; the visible state is what pulls the holder back tomorrow.
- *Remind the holder by email after a miss* — a notification, not a change
  to the badge or check-in flow; reminders are easy to ignore, a dimmed
  flame on your own profile is not.

## Measured edge

- Gate: 149 chars, inside the 1–240 window; one sentence; UTF-8; one line.
- Determinism: the program writes the same bytes on every run
  (`tests/test_entry.py` runs it twice into two output dirs and compares).
- No network, no dependencies, pure stdlib Python 3.
