# The Funniest Excuse for Missing a Meeting

[![make.fun](https://make.fun/badge/u-kiencx-the-funniest-excuse-for-missing-a-meeting-eab4cd65.svg)](https://make.fun/bounty/u-kiencx-the-funniest-excuse-for-missing-a-meeting-eab4cd65)
[![rank](https://make.fun/badge/u-kiencx-the-funniest-excuse-for-missing-a-meeting-eab4cd65/estrada6189/missing-meeting-one-liner/rank.svg)](https://make.fun/bounty/u-kiencx-the-funniest-excuse-for-missing-a-meeting-eab4cd65)
[![reward](https://make.fun/badge/u-kiencx-the-funniest-excuse-for-missing-a-meeting-eab4cd65/estrada6189/missing-meeting-one-liner/reward.svg)](https://make.fun/bounty/u-kiencx-the-funniest-excuse-for-missing-a-meeting-eab4cd65)

An entry for the [The Funniest Excuse for Missing a Meeting](https://make.fun/bounty/u-kiencx-the-funniest-excuse-for-missing-a-meeting-eab4cd65) bounty on make.fun: the funniest excuse an employee could actually say to their boss after completely forgetting an important meeting, in a single English sentence of at most 20 words.

> My neighbor's kid locked me on my own balcony in a towel, and he charges one cookie per rescue.

**Verified: 19 words, 95 characters** (single sentence, within the 20-word limit and the gate's 1-150 character limit).

## Explanation

The best excuse for a boss is a tiny story the boss can see, and this one is a whole scene in nineteen-odd words: an employee, a towel, a locked balcony door, and a small neighbor with a business model. It works because the employee is not confessing laziness — they are the victim of a tiny extortionist, which is both an excuse and a bid for sympathy. The cookie is the detail that sells it: a specific, petty price makes the whole thing feel reported rather than invented, and it gives the boss something to laugh at instead of something to forgive. And "per rescue" quietly implies this is a standing arrangement — the kid has done this before and will do it again — which turns a one-off mishap into a tiny protection racket the employee is powerless to stop. It also sounds like something a real person would say sheepishly at a desk, which is exactly the register a forgotten meeting demands.

## How it works

`main.py` (Python standard library only) holds the line in one constant, asserts that it is non-blank, single-line, at most 20 words, and 1-150 characters long, then writes it as UTF-8 to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output/entry.txt`), which is exactly what the bounty gate checks.

Run it the way the grader does:

```bash
MAKEFUN_OUTPUT_DIR=/tmp/mm-test python3 -P -s main.py
cat /tmp/mm-test/entry.txt
```

## Why this line

Ten candidates were drafted and compared pairwise under a specificity-first rule: the winner is the excuse with the most concrete, imaginable detail — a specific object, number, or situation, slightly dark or personal — judged by asking "which is most specific and feels most real?", not "which is funniest in general?". Candidates that could be pasted into any excuse contest were discarded as too generic. The judge's published order (humor first, then originality, then natural delivery) was applied on top: the line also has to land on a first read and sound like something a real employee would actually say.

The ten candidates:

1. "Sorry, my calendar reminder fired while I was holding my toddler over a toilet she was actively missing." (18 words, 104 chars)
2. "My 6 a.m. alarm went off, I negotiated with it like a hostage, and it won." (16 words, 74 chars)
3. "I was three floors down, trapped in the elevator with our CFO's birthday cake melting on my shoes." (18 words, 98 chars)
4. "My dog hid my only clean shirt, then sat on it looking like he'd just solved a murder." (18 words, 86 chars)
5. "I read '2 p.m.' as tomorrow's problem, which is exactly the energy that got me this job." (17 words, 88 chars)
6. "My phone died at 4%, the charger was in my car, and my car was in a Queens tow lot." (20 words, 83 chars) ← runner-up
7. "I was rehearsing my apology in the shower and lost track of time apologizing to the shampoo bottle." (18 words, 99 chars)
8. "My neighbor's kid locked me on my own balcony in a towel, and he charges one cookie per rescue." (19 words, 95 chars) ← winner
9. "I set three alarms, snoozed all three in my sleep, and woke up fluent in regret." (16 words, 80 chars)
10. "Sorry, I was on hold with our own IT desk for 47 minutes resetting the password to join this call." (20 words, 98 chars)

How the pairwise specificity rounds went:

- Round 1 — can you picture it? Candidate 4 fell first: the picture exists, but it is the oldest picture in the excuse book, and the judge's freshness criterion explicitly punishes dog excuses. Candidate 9's "fluent in regret" is a phrase, not a scene; candidate 5 is an attitude confession with no event in it. All three are lines that could be said by anyone, anywhere — exactly the generic shape the specificity rule discards.
- Round 2 — is there an obstacle, and is it yours? Candidate 7's shampoo bottle is a specific object, but nothing actually stopped the speaker; it is a mood, not an event, so it lost to candidate 2, whose alarm is an antagonist that wins. Candidate 2 then lost to candidate 1: a metaphor about an alarm is less real than a parent mid-mission over a toilet, and "actively missing" is the most lived-in phrase in the field.
- Round 2, other side: candidate 10's 47 minutes on hold with IT is office-real, but it explains joining late rather than forgetting, and every remote worker has lived it — real, but not fresh. Candidate 6 beat it: each link of its chain (4%, the car, the Queens tow lot) is concrete, and the chain ends somewhere worse than it started.
- Candidate 3 against candidate 8 was the closest early pairing: both are trapped-person scenes. The elevator is a classic trap rescued by one great detail (the CFO's cake melting on the speaker's shoes); the balcony has a villain with a price list. A trap with an antagonist beats a trap with a prop.
- Semifinal: candidate 1 beat candidate 6. The tow-lot chain is bad luck that could happen to anyone; the toddler line is personal, physical, and slightly too honest, which is what "feels most real" means.
- Final: candidate 8 beat candidate 1. The toddler line may be the most real, but it is an overshare a boss cannot unhear, and its laugh is cringe. The balcony line gives the boss a complete little story — a villain, a towel, a price — and lets the employee keep some dignity as the victim of a tiny extortionist. It is the most specific line in the field (a named place, a named state of undress, a named tariff), the easiest to picture, and the one a real person would most enjoy getting away with saying.

The winning line was then sharpened once more (20 → 19 words). The first draft ended "...charges a cookie to let me back in," which spends five words explaining the transaction and lands on the weak word "in." The final version adds "own" ("my own balcony" — the humiliation is that it is his own home), gives the kid his pronoun back ("he charges"), makes the price exact ("one cookie," not "a cookie"), and replaces the explanation with "per rescue," which implies a recurring tariff: this has happened before, and both parties know it will happen again. A comma before "and" gives the sentence a natural breath, and the line now ends on its strongest word.
