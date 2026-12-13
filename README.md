# OSINT Handbook

**English** · [Українська](uk/README.md)

A working method for open-source research and due diligence: how sources are
verified, what each registry does and does not give, where attribution stops.

Yaroslav Hlushko, cybersecurity student. I write and maintain this method: [github.com/gravemyprade](https://github.com/gravemyprade)

The Ukrainian tree in [`uk/`](uk/) is a translation of this one. Where the two
differ, the English text is the current one.

## What this repository is

Method, not findings. It documents the rules I work by and the procedures I
follow. Alongside the registries there will be a matching collection of the
tools I use: what each gives and where its limits are; it fills in gradually.
Case write-ups are added as they are finished.

The work runs on two tracks, and I keep them apart: the analytical method is
the same for both, the rules of collection are not. **Identification** starts
from material or an account and establishes who, which unit, where or when.
The material may be my own find, but the identification itself is done within
a volunteer project, and its approach follows how the investigation develops.
**A commissioned check** — compliance, due diligence,
reporting for a client — starts from a name or a registration code and answers
a client's question under a stated basis, by lawful means only and only about
the subject of the task. [method/flow.md](method/flow.md) sets out where the
two diverge, and [method/admissibility.md](method/admissibility.md#two-tracks-kept-apart)
where the line between them runs.

## What is not here

No real subjects. No names, photographs, profile links or identifying details of
any person or company I have researched.
Control queries in the registry entries use listed, state or widely known
companies, public figures, or generic names and words; none of them is a
subject of my work. Open-source does not mean publishable:
compiling public fragments into a dossier about a living person and putting it
on the internet is doxxing, whatever the sources were.

Case write-ups here are training cases of five types, each marked with its
type. Write-ups of real work, structures and work against an operation, are
kept for safety in a separate private repository and written up as they are
documented; the method they follow is the one here. The rule in full is in
[cases/README.md](cases/README.md).

## Four principles

**A primary source outranks an aggregator.** An aggregator is a lead, not a
finding. Where sources disagree, the disagreement is recorded, not smoothed over.

**No attribution without a shared identifier.** A name match is a coincidence
until something else ties the records together. Attributing someone else's record
to a person is a worse failure than finding nothing.

**The absence of a finding is a finding, if the scope of the search is stated.**
Every report carries its own limits: which registries were closed, which data was
paid, which sources were not worked.

**The boundary moves with the basis.** What may be collected is decided by the
basis of the task — the lawful basis in commissioned work, the project and its
recorded limits in volunteer identification — not by what is technically
reachable or by what the person asking would like. The same technique can be admissible in one
context and excluded in another, and the context is settled before collection
starts.

## This document changes

A working method, not a finished standard. It is rewritten as my own practice
rewrites it: a rule that failed in a case is rewritten from that case, a
registry entry is replaced when the registry changes, and anything I have not
actually done stays marked as not done. Every registry entry marked checked
carries the date; the rest are marked not checked. The state of the main rules
is in [STATUS.md](STATUS.md). The text will differ from one month to the next,
and in places it will contradict an earlier version of itself — the later
version is the one that survived contact with work.

A method is not a script. A sequence applied the same way regardless of the
subject is a procedure, and a procedure fails in two directions: it misses what
the particular case needed and does not notice, and repeated unchanged it
becomes recognisable, because a fixed order of steps is itself a signature.
What the method fixes is which questions are asked and which thresholds hold.
Which steps apply, in what order, and which are skipped is decided case by case.
A step skipped with the reason recorded is part of the method. A step skipped
silently is a hole in the report.

## How this was written

This repository was written with AI assistance, and the commit history shows
it. What is mine is the method: which questions get asked, where the
thresholds sit, what may be collected and under what basis, and the practice
all of that came out of. The registry checks are mine: the control queries
are run by hand and dated. The AI also re-reads each source's own pages and
documentation against my notes; where it met something I did not, such as a
bot check, the entry says so. The AI contributed structure, editing, the English
version, and the search for contradictions between files. The split is stated
because [method/ai-workflow.md](method/ai-workflow.md) requires marking which
stages used AI — a rule I write for reports, applied to this text.

## Contents

| Section | What it holds |
|---|---|
| [**`method/flow.md`**](method/flow.md) | **Start here.** How a case runs: the order the rules are applied in, where the decisions are, and where identification and a commissioned check diverge |
| [`method/`](method/) | The rules themselves: verification, source hierarchy, attribution, competing hypotheses, admissibility, working with AI |
| [`registries/`](registries/) | Source reference: what each registry gives, what it does not, access conditions, date checked — plus an index of what exists but is not checked |
| [`checklists/`](checklists/) | Procedures: identification, a legal entity check, a person check |
| [`cases/`](cases/) | Exercise write-ups |
| [`templates/`](templates/) | The case write-up template |
| [`STATUS.md`](STATUS.md) | Which rules have practice behind them |
| [`references.md`](references.md) | Where the rules come from |

## Licence and intended use

Published for lawful research: compliance, due diligence, journalism, security
analysis and training. Not a guide to surveilling private individuals.
