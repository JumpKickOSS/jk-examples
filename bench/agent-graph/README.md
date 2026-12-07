# agent-graph — what an agent reads before it finds the code

A coding agent pays for every token it reads. This benchmark asks ten navigation questions about
`06-production/hotel-reservations` ("where is the weekend uplift applied", "how is a double booking
prevented", …) and counts, for each way of finding code, two things: **find**, the tokens read
until an answer file is named, and **hold**, until the answer's code has been read.

| Method | Find | Hold |
|---|---|---|
| **grep** | `grep -rni` for the task's words, then whole files by hit count until one is an answer file | the same: it read the file to find it |
| **graphify** | `graphify query "<question>"` over graphify's graph of the tree | plus the answer file opened whole (graphify names a file and line; it has no reader) |
| **jk** | `jk code query "<question>"` | plus `jk code read <Type> --view structure` (declarations, no bodies), the step jk's agent guide prescribes instead of opening the file |

A graph method that does not name an answer file opens it whole, in both counts. Tokens are
characters ÷ 4 for every method. `tasks.toml` holds the questions, grep words and answer files.

```sh
bench/agent-graph/run.py                                   # grep and jk
bench/agent-graph/run.py --graphify ~/src/oss/graphify     # and graphify, from its checkout (uv)
```

Each run appends a row to `results/<date>.jsonl` and regenerates [RESULTS.md](RESULTS.md), whose
last section is the ratchet a later run must hold: neither of jk's totals may rise, and it may not
find fewer answers in its own output.

## What this does and does not measure

It measures retrieval: tokens to the right file, with each tool's default budget. It does not run
an agent end to end; an agent's reasoning and edits cost the same whichever tool found the file.
The grep column is the habit the guide replaces, not a strawman: it opens files the way an agent
without a graph does. Questions are phrased the way a person asks, not with the code's names —
which is what `[graph.aliases]` in the project's `jk.toml` is for.

## Ratchet history

- **2026-10-22, jk 0.20.0** (`jk graph query`): find 15,526, hold 16,663, 10 of 10.
- **2026-12-07, jk branch `ws-root`** (`jk code query`, JK-82FY2): find 15,475, hold 17,389, 10
  of 10, the same in two runs. Before it, `jk code query` on jk main named 5 of 10 (find 15,507,
  hold 16,904): it seeded only on question words that were a symbol's whole name, walked one hop,
  ignored `[graph.aliases]` and took test sources as seeds, so an answer whose words sit in a
  constant's words (`WEEKEND_PERCENT`, `LONG_STAY_DISCOUNT_PERCENT`), a doc summary ("the front
  desk signs in"), an annotation (`@ExceptionHandler`) or two hops from what the question names
  (`AvailabilityQueries` through `BookingService.book`) was missed. The query ranks again as
  0.20.0's did (words of names, docs, annotations and paths weighted by rarity, the project's
  aliases) and walks three hops. Hold rose by 726: the second step, `jk code read <Type> --view
  structure`, costs 1,914 tokens over the ten answers against 0.20.0's 1,137, because every read
  now ends with the file's `sha <path>@<digest>` line (what an edit is checked against) and the
  answer's tier, and `Reservation` names the front end's TypeScript interface as well as the
  record. A read of a type no longer prints its constructor a second time (that was 183 more).
  graphify was not run.
