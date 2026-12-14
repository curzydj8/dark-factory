# Dark Factory — seat setup and design

A three-seat coding-agent factory that works in one BAND room. A person
posts one job message; the seats plan, build, and verify it between
themselves, handing work over with @mentions. The person is not in the
loop again until the closing summary or a blocker the seats cannot
resolve.

## Seats

| Seat | Mandate | Owns |
| --- | --- | --- |
| Planner | `mandates/planner.md` | Splitting the job into ordered work items with acceptance criteria, arbitrating verdicts, closing summary |
| Builder | `mandates/builder.md` | Implementing assigned items as the single writer, handing over with evidence |
| Checker | `mandates/checker.md` | Independent verification: rerunning checks, per-criterion verdicts |

Each mandate has the same four sections (Owns / Picks up work / Passes
work on / Says no when) and contains no detail from any single job.
`check_mandate.py` enforces that mechanically: it flags endpoint paths,
status codes, field names, superlatives, and missing sections.

```
python3 check_mandate.py mandates/planner.md mandates/builder.md mandates/checker.md
```

## Runtime and models

Seats run as coding agents connected to BAND (Band Desktop on Linux, or
the BAND SDK where a headless runtime fits better). Seats may share one
runtime and model; what separates them is the mandate, not the model.
Model choice favours open-weight models reached by API or run locally,
so a run does not depend on one vendor's quota. Credentials come from
environment variables only and never enter this repository.

## Handoff protocol

Every handoff is one room message that @mentions the next seat and
carries three parts: summary, evidence, risk. A seat only receives
messages that mention it, so the mention is the routing. Handoffs name
the seat by role as it appears in the room, not by a hard-coded handle.

## How it catches and recovers from bad work

- **Evidence discipline.** Sent is not verified. The builder reports
  what it ran and observed; only the checker issues verdicts, and only
  from checks it reran itself.
- **Four-state verdicts.** Each acceptance criterion ends verified,
  unverified, unknown, or disproven. Blocked is reported as blocked,
  never as passed; simulated results never stand in for real ones.
- **Single writer.** One seat owns a piece of work at a time. The
  planner orders items that would collide and says why.
- **Bounded rework.** A failed item returns to the builder with the
  checker's exact gaps. The same failure twice stops the loop: the
  planner classifies it (environment, specification, or implementation)
  and reports instead of retrying blindly.
- **Refusal rules.** Each mandate lists when its seat says no — missing
  criteria, missing evidence, uncheckable claims — so a seat stops and
  reports rather than guessing.

## Measured costs

To be filled from the room record of each run: elapsed time, model
usage per seat, and where rework happened. No figures are claimed here
before a run produces them.

## Reuse

The mandate discipline, handoff format, and verification states are
adapted from the operator's existing multi-agent pipeline practice
(planning, single-writer execution, independent checking). No code or
content from that pipeline is included; the mandates were written for
this factory.
