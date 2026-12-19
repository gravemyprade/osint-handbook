# OSINT Handbook

**English** · [Українська](uk/README.md)

A working method for open-source research and due diligence: how sources are
verified, what each registry does and does not give, where attribution stops.

Yaroslav Hlushko, cybersecurity student. I write and maintain this method: [github.com/gravemyprade](https://github.com/gravemyprade)

The Ukrainian tree in [`uk/`](uk/) is a translation of this one. Where the two
differ, the English text is the current one.

## What this repository is

This repository describes how I work: the rules I follow and the procedures I
use. It does not hold findings. A matching collection of the tools I use will
sit alongside the registries, with what each gives and where its limits are.
It fills in gradually. Case write-ups are added as they are finished.

The work runs on two tracks, and I keep them apart. Both use the same
analytical method; the rules of collection differ. **Identification** starts
from material or an account and establishes who, which unit, where or when.
I do it for a volunteer project, or alone where the track's basis exists;
before any public naming, the result goes to a project or the authorities. Its
approach follows how the investigation develops.
**A commissioned check** (compliance, due diligence or reporting for a client)
starts from a name or a registration code. It answers a client's question
under a stated basis, by lawful means only and only about the subject of the
task. [method/flow.md](method/flow.md) sets out where the two diverge, and
[method/admissibility.md](method/admissibility.md#two-tracks-kept-apart)
where the line between them runs. Most volunteer methods do not carry over
into a commissioned check: the report has to stand up before a regulator, a
court and the client's compliance, and what they produce cannot be cited in it.

## What is not here

No real subjects. No names, photographs, profile links or identifying details of
any person or company I have researched.
Control queries in the registry entries use listed, state or widely known
companies, public figures, or generic names and words; none of them is a
subject of my work. Material from open sources is not automatically
publishable. Compiling public fragments into a dossier about a living person
and putting it on the internet is doxxing, even if every source was public.

Case write-ups here are training cases of five types, each marked with its
type. Write-ups of real work (structures and work against an operation) are
kept in a separate private repository for safety and written up as they are
documented. They follow the same method as this one. The rule in full is in
[cases/README.md](cases/README.md).

## Four principles

**A primary source outranks an aggregator.** An aggregator gives a lead; the
finding comes from the primary source. Where sources disagree, I record the
disagreement as it is and do not pick one version to remove it.

**No attribution without a shared identifier.** A name match stays a
coincidence until a shared identifier ties the records together. Attributing
someone else's record to a person does more harm than finding nothing.

**The absence of a finding is a finding, if the scope of the search is stated.**
Every report states its own limits: which registries were closed, which data was
paid, which sources were not worked.

**The boundary moves with the basis.** The basis of the task decides what may be
collected. In commissioned work that is the lawful basis. In volunteer
identification it is the track's subject and the limits recorded for the project
or in the decision log. What is technically reachable, or what the person asking
would like, does not decide it. The same technique can be admissible in one
context and excluded in another, so the context is settled before collection
starts.

## This document changes

The method changes as I use it. A rule that failed in a case is rewritten from
that case, a registry entry is replaced when the registry changes, and anything
I have not actually done stays marked as not done. Every registry entry marked
checked carries the date; the rest are marked not checked. The state of the
main rules is in [STATUS.md](STATUS.md). Where the current text contradicts an
earlier version, the current text applies.

The method does not set one fixed sequence of steps. A sequence applied the
same way to every subject has two problems. It misses what a particular case
needed and gives no sign that anything was missed. Repeated unchanged, it also
becomes recognisable, because a fixed order of steps is itself a signature.
The method fixes which questions are asked and which thresholds hold. Which
steps apply, in what order, and which are skipped is decided case by case. A
skipped step is recorded with the reason. A step skipped without a recorded
reason leaves a gap in the report.

## How this was written

This repository was written with AI assistance, and the commit history shows
it. What is mine is the method: which questions get asked, where the
thresholds sit, what may be collected and under what basis, and the practice
all of that came out of. The registry checks are mine: the control queries
are run by hand and dated. The AI also re-reads each source's own pages and
documentation against my notes; where it met something I did not, such as a
bot check, the entry says so. The AI contributed structure, editing, the English
version, and the search for contradictions between files. I state the split
because [method/ai-workflow.md](method/ai-workflow.md) requires marking which
stages used AI. I wrote that rule for reports and apply it to this text too.

## Contents

| Section | What it holds |
|---|---|
| [**`method/flow.md`**](method/flow.md) | **Start here.** How a case runs: the order the rules are applied in, where the decisions are, and where identification and a commissioned check diverge |
| [`method/`](method/) | The rules themselves: verification, source hierarchy, attribution, competing hypotheses, admissibility, working with AI |
| [`registries/`](registries/) | Source reference: what each registry gives, what it does not, access conditions, date checked. Also an index of what exists but is not checked |
| [`checklists/`](checklists/) | Procedures: identification, a legal entity check, a person check |
| [`cases/`](cases/) | Exercise write-ups |
| [`templates/`](templates/) | The case write-up template |
| [`STATUS.md`](STATUS.md) | Which rules have practice behind them |
| [`references.md`](references.md) | Where the rules come from |

## Licence and intended use

Published for lawful research: compliance, due diligence, journalism, security
analysis and training. Not a guide to surveilling private individuals.
