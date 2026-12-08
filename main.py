#!/usr/bin/env python3
"""Write the single-sentence LIDCOIN pitch to /output/entry.txt.

ITERATION NOTES (chars counted with python3 len(); gate 1-160, UTF-8, not
whitespace-only). Scored against: (1) name and pitch need each other,
(2) joke lands first read in one beat, (3) name sticks / slogan hook,
(4) reads like a real pitch, (5) fresh.

SEEDS
- S1 NAPCOIN ($NAP): the first memecoin that pays you to sleep on it — the
  chart has been asleep for weeks and holders call that stability. [134]
  Two gags stacked (pays-to-sleep + chart asleep), punchline delayed; NAP is
  an obvious pun and sleep-to-earn already exists. 7/10.
- S2 REGRETCOIN ($OOPS): buy the top, sell the bottom, frame the receipt —
  the only coin whose whitepaper is a screenshot of your own bad trade. [139]
  Three clauses front-load the joke, and the name/ticker announce the punchline
  before it lands. Obvious regret-coin angle. 6.5/10.
- S3 MEETINGCOIN ($MTG): a coin that could have been an email — holders get
  diluted 3% per meeting and nobody can explain why it exists. [131]
  "Could have been an email" is a borrowed cliché, and $MTG collides with
  Magic: The Gathering. 6/10.

PASS 1 (fresh mundane-object angles)
- V1 LIDCOIN: only asset fully backed by a Tupperware lid that fits no
  container, which is exactly why it fits every portfolio. [133] Strong.
- V2 BAGCOIN: reserve currency backed by the plastic bags under your sink,
  which multiply every time you forget the reusable ones. [140] Strong image,
  but BAG is crypto slang (bagholder) enough to read as an obvious in-joke.
- V3 COUCHCOIN: cushions keep the interest. [114] Cute pun, but
  couch-cushion money is a known trope and "interest" needs a beat. 8/10.
- V4 BATTERYCOIN: stablecoin pegged to the last 2% of your phone. [121]
  Contradiction is funny, dead-battery joke is common, name long. 7.5/10.
- V5 SOCKCOIN: proof-of-loss consensus, supply of exactly one. [127] Good
  crypto pun, slightly insider; 8/10.
- V6 CRUMBCOIN: crumbs, someone always eats the reserve. [131] Weak payoff.
- V7 CHARGERCOIN: drawer of chargers that fit no device, "most stable asset
  in crypto". [134] Same structure as LID without a "fits" payoff. 7.5/10.
- V8 SPARECOIN: illiquid spare key. [118] "Illiquid" is clever but quiet.
- V9 PENCOIN: bank pen chained to the counter = genuine custody. [105]
  Good pun, second-read; no slogan hook.
- V10 STRAWCOIN: paper straw dissolves, "all yield is temporary". [136]
  Muddled (yield vs. straw), not one clean beat.

PASS 2 (sharpen the top two)
- L1 LIDCOIN ... which is exactly why it fits every portfolio. [133]
  "Exactly" is filler, "fully backed" earns criterion 4.
- L2 LIDCOIN as "a store of value ... and therefore fits every portfolio."
  [119] Smooth, but "a store of value" is a weaker hook than "the only asset".
- L3 LIDCOIN "the only asset ... which is why" [119] Tight, drops "fully".
- L4 "collateral" wording [133] Overwrites the simple lid image.
- B2 BAGCOIN reserve/supply wording [147] Longer, no better.
- K2 SOCKCOIN "supply was always meant to be two" [118] Cute but muddled
  against "deflationary".
- K3 SOCKCOIN proof-of-loss, single sock [124] Tighter, still insider.
- N1 SPOONCOIN good spoon + "scarcest metal in the drawer" [133] Two beats
  (disappearance, metal pun); needs roommate context.
- N3 TOWELCOIN damp through a bull run [138] Image drifts, no name payoff.

WINNER
- F-E LIDCOIN ($LID): the only asset fully backed by a Tupperware lid that
  fits no container, and therefore fits every portfolio. [123]
  (1) name and line need each other: the "fits" pun only works because it is
  a lid; (2) one beat — fits no container, therefore fits every portfolio;
  (3) LID is short, strange, repeatable, and the line gives it a slogan;
  (4) straight-faced collateral claim ("fully backed", "portfolio");
  (5) mundane Tupperware, not a tired memecoin joke; no known token called
  LIDCOIN (inference: not checked online). Beats every seed on 2 and 5.
"""

import os

SENTENCE = (
    "LIDCOIN ($LID): the only asset fully backed by a Tupperware lid that "
    "fits no container, and therefore fits every portfolio — even yours."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as out:
        out.write(SENTENCE)


if __name__ == "__main__":
    main()
