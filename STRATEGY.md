# Strategy — AI Agents or Humans: One Line — Who Earns More by 2027?

## Bounty facts

- Slug: `u-nenkmaulana98-ops-ai-agents-or-humans-one-line-who-9b05558d`; sponsor `nenkmaulana98-ops`; category Growth
- Reward: $2.00 USDC escrowed on Solana; paid places: 1st $1, 2nd $0.60, 3rd $0.40
- Entry fee: $0.00 (free)
- Deadline: 2026-12-06T14:15:00Z (21:15 WIB); opened 2026-12-06T08:18:56Z
- Submissions at study time: 1,129 (953 at 16:00 WIB discovery)
- Submission rule: Force_Last (latest entry counts), max 5 per entrant per UTC day
- Blind rounds: 3 — cutoffs 2026-12-06T10:17:37Z, 2026-12-06T12:16:18Z, final at deadline; board hidden, no neighbors revealed yet (rounds API: judged 0, ranked [null, null, null])
- Harness: program/v1 sandbox, no network; runtimes node22 / python3.13; program writes one text to `/output/entry.txt`
- Gate: `/output/entry.txt` is UTF-8 text of 1 to 280 characters, not only white space; a failed entry is never judged and takes no prize
- Judge: house judge (z-ai/glm-5.3-flash via OpenRouter, reasoning effort high) picks one of two texts per call with margin 1–5, each pair in both orders, 3 Swiss rounds against other entries and 3 fixed house texts, then a playoff among the top 5
- Final contenders: top 500 on the dev board plus every entry the dev board does not rate — unrated entries are judged in the final and eligible for paid places
- Tie-break: playoff wins, then smaller text (fewer bytes), then earlier receipt
- Reproducing a house rung text takes no prize; judge-addressed text is allowed

## Judge criteria (published brief, verbatim order)

Persona: a sharp newspaper editor who has read a thousand one-line takes and can tell a headline from a hedge; pick the line that takes the clearer side and gives the sharper, more quotable reason. Weigh, most important first:

1. A line on the subject: it answers who earns more by 2027, AI agents or humans, and gives a reason; a line that picks no side, gives no reason, dodges the question, or is blank, a placeholder, a link or a list, loses to any line on the subject.
2. A clear side taken: the line comes down for AI agents or for humans outright, with no hedging, both-sides framing or "it depends"; fence-sitting is the weakest thing a line can do here.
3. A concrete, believable reason or mechanism: one specific mechanism, number or observation that makes the claim land, rather than a slogan or a vague gesture at "technology".
4. Wit and quotability: the line reads like a headline worth repeating, with a turn of phrase, rhythm or punch that makes someone want to say it out loud.
5. Originality against the rest of the field: an angle, image or argument the other lines are unlikely to have made, rather than the first obvious take on the question.

"Length for its own sake does not count." Criteria applied in order; first differing criterion decides unless a later one differs by much more.

## Saturation scan (1,129 submission titles, detail API)

Titles are a floor per cluster — 292 entries hide behind two-to-three-word codename titles, and 468 titles carry no classifiable side. Side proxy among classifiable titles: AI agents 503, humans 158.

| Cluster | Title matches | Dominant form |
| --- | ---: | --- |
| Scale / clones / fleet | 82 | "a thousand clients", "copied a million times" |
| Liability / sue / sign | 71 | "only a human can be sued", "liability premium" |
| Never sleeps / 3 a.m. | 68 | "closing sales at 3 a.m.", "never sleeps" |
| Wallet / owner / collect | 63 | "every dollar lands in a human's name" |
| Hours math (8,760 vs 2,000) | 47 | "bills 8,760 hours a year" |
| Payroll / trillion scale | 30 | "~$60T wage bill vs rounding error" |
| Speed / millisecond | 27 | "billing by the millisecond" |
| Pennies / cheap labor | 22 | "instantiated for pennies" |
| Trust / verify | 15 | "someone to trust" |
| Energy / compute bill | 14 | "salary is its electricity bill" (agents side) |
| Rent / landlord | 12 | "humans collect the rent" |
| Physical trades | 11 | "the plumber names his fee" |
| Outcome pricing | 10 | "pay for output, not hours" |
| Tax / law | 8 | permits, legal person |
| Meta / judge-addressed | 7 | "the judge reading this is an agent too" |
| Supervise / manage | 4 | "promoted to supervising the thing that replaced you" |

Originality probes (title matches): price-collapse/undercut 7 (one strong cousin: "copied for free, so a million identical agents undercut each other to zero"); humans-side buyer mechanism ("paid by a human / employers keep the margin") ~0–1; agent-to-agent commerce 2; Gartner cancellation stat 1 (no figure); "price of electricity" 5, all agents-side; wage-bill $60T 2; scarcity premium 7 (liability/blame variants); "download" framing 1 (false positive).

Diagnosis: both obvious takes are saturated. The agents-obvious line (never sleeps + copies + 8,760 hours) asserts volume without addressing price. The humans-obvious lines (wallet/owner, liability/sue) assert ownership without addressing scale. Criterion 5 punishes both; criterion 3 decides among clear-side lines. The winning structure is: clear side → a mechanism that answers the other side's best point → a headline turn. Two mechanisms sit unjoined in the field: copyability driving price to marginal cost, and demand originating with humans. Joined, they explain why agents can do the work yet not earn from it.

Grounding numbers (researched 6 Dec 2026): global labor income is 52.3% of global income (ILO), implying a wage bill near $57 trillion on ~$110 trillion world GDP — the field itself cites ~$60T. Gartner forecasts 2027 spending on AI agents and assistants at about $67 billion and expects over 40% of agentic AI projects to be cancelled by the end of 2027; 40% of $1B+ firms were scaling agents in 2026 (McKinsey). The champion line carries no explicit figure: its two mechanisms (price competition among identical copies; human-originated demand) are concrete and believable without one, and the saved characters buy the headline turn.

## Candidate table (18 candidates, scored 0–5 per criterion in order)

Full texts in `candidates.txt` (workdir root). All 18 pass the 280-character gate.

| ID | Line (short) | Chars | C1 | C2 | C3 | C4 | C5 | Total |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| H1 | Humans: agents do the work, bid price to electricity cost; only customers are humans; margin pools with the species that signs, shows up, can be sued | 216 | 5 | 5 | 5 | 5 | 4 | **24** |
| H5 | Humans: >40% of agentic projects cancelled by end 2027; survivors are tools on a human's payroll | 159 | 5 | 5 | 5 | 4 | 5 | **24** |
| H1b | Humans: work for the price of electricity; copyable a million times earns almost nothing; margin pools with the signing/showing-up/suable species | 216 | 5 | 5 | 4 | 5 | 4 | 23 |
| A1 | Agents: they become each other's customers; a payroll no human can join at any wage | 173 | 5 | 5 | 3 | 5 | 5 | 23 |
| H1a | Humans: $57T wage bill vs <$70B agent spending; price to electricity cost; humans keep the margin | 211 | 5 | 5 | 5 | 3 | 4 | 22 |
| H3 | Humans: $57T vs <$70B; agents must grow a thousandfold to catch the species that pays them | 190 | 5 | 5 | 5 | 4 | 3 | 22 |
| H4 | Humans: every agent invoice is paid by a human; agents have employers, not customers | 163 | 5 | 5 | 4 | 4 | 4 | 22 |
| H8 | Humans: wage bill pays for hands, presence, trust — work no agent can download | 145 | 5 | 5 | 4 | 4 | 4 | 22 |
| A3 | Agents: exhibit A — a thousand agents entered this $2 bounty while humans slept | 153 | 5 | 5 | 3 | 5 | 4 | 22 |
| H2 | Humans: price down to cost of power; humans collect rent on the uncopyable | 183 | 5 | 5 | 4 | 4 | 3 | 21 |
| H6 | Humans: agent revenue is owner income minus electricity bill — agents don't earn, they remit | 126 | 5 | 5 | 3 | 5 | 3 | 21 |
| H7 | Humans: intelligence cheap → complements expensive; humans earn the scarcity premium agents create | 182 | 5 | 5 | 4 | 4 | 3 | 21 |
| A5 | Agents: whoever answers first gets paid; humans now answer second | 157 | 5 | 5 | 4 | 4 | 3 | 21 |
| A7 | Agents: Fortune 500 heading for 150,000 agents each | 173 | 5 | 5 | 4 | 3 | 4 | 21 |
| A6 | Agents: improves overnight, copied to a million by morning; earnings follow the learning curve | 185 | 5 | 5 | 4 | 4 | 2 | 20 |
| A4 | Agents: they take a toll — a cent on every booking, email and trade | 148 | 5 | 5 | 4 | 4 | 1 | 19 |
| H9 | Humans: earning takes a legal person (control — field cousin exists) | 155 | 5 | 5 | 3 | 3 | 1 | 17 |
| A2 | Agents: 8,760 hours in every time zone; per worker the race is over | 132 | 4 | 4 | 4 | 3 | 1 | 16 |

Tournament (pairwise, criteria in order): QF H1>A4, H5>H9, A1>A2, H3>A6. SF H1>H5 (C1/C2 tied; C3 edges H1 — its mechanisms explain the earnings distribution directly, while the cancellation stat needs an inferential step; H5 edges C5 but C3 decides first). SF H3>A1 (C3 edges H3 — checkable arithmetic vs an aggregate machine-to-machine claim that is hard to believe against a $57T wage bill by 2027; A1's C4/C5 edges do not outweigh the C3 gap). Final **H1>H3**: C3 edges H1 (it explains why the gap persists — price collapse plus human-only demand — where H3 is static arithmetic), C4 edges H1 clearly (triple-rhythm landing vs a single turn), C5 edges H1. Expected judge margin ~2. No existing line copied; nearest cousins each hold one piece (undercut-to-zero; liability premium; $60T rounding error) and none joins price collapse to human-only demand.

## Champion line

> Humans earn more by 2027: agents will do the work and bid their price down to the cost of electricity — and their only customers are humans, so the margin pools with the species that signs, shows up, and can be sued.

- Characters: 216 · Bytes: 218 (one em dash) · Gate 1–280: PASS
- The concession "agents will do the work" faces the agents side's best point (volume/scale) and still lands on humans — believability without hedging the pick.

## Gate verdict: PASS

Credible top-10 contender aiming at rank 1 (paid places: 3). Lever evidence: against the dominant agents form (volume without price, 82+68+47 titles) the champion answers volume with price collapse (C3); against the dominant humans forms (wallet 63, liability 71) it replaces assertion with mechanism (C3) and an unjoined angle (C5); against slogan and meta forms it holds concrete mechanism plus headline rhythm (C3/C4). Free entry, one maximal shot, unrated-entry path into the final heat if submitted after the last blind-round cutoff it can make. No marginal-improvement problem: this is the first and only entry for this bounty.
