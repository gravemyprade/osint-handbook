# Commissioned check

[README](../README.md) · [Routes](../README.md#two-routes-through-the-method) · [Українська](../uk/commissioned/1-track.md)

Track A of [How a case runs](../method/1-flow.md): the opening of a commissioned check
and its report. The rules that run throughout, preparation and steps 1–7 are
shared with identification and stay in [method/1-flow.md](../method/1-flow.md). The route in
reading order is in the [README](../README.md#two-routes-through-the-method);
the working lists are the [person](4-checklist-person.md) and
[legal entity](5-checklist-legal-entity.md) checklists. The rules for this
track alone are in the same folder: [what stays out of a commissioned check](2-what-stays-out.md)
and [sources in a commissioned check](3-sources.md).

## A · Commissioned check

```mermaid
flowchart TD
    A1([A · Commissioned check]) --> B1{Basis and scope<br/>settled?}
    B1 -- no --> X1[Not taken]
    B1 -- yes --> P1[Prepare]
    P1 --> C1[1 · Intake: what was given]
    C1 --> E1[3 · Records and registries, early]
    E1 --> D1[2 · Discovery within<br/>the admissibility list]
    D1 --> H1{4 · Does it attach<br/>to the subject?}
    H1 -- identifier --> I1[Attribution]
    H1 -- name only --> J1[Candidate set]
    J1 --> F1{5 · Another axis?}
    F1 -- yes, change the axis --> C1
    F1 -- no --> K1
    I1 --> K1{More than one<br/>explanation?}
    K1 -- yes --> L1[6 · Eliminate versions]
    K1 -- no --> M1[7 · Probability and<br/>confidence]
    L1 --> M1
    M1 --> O1([Report to the client])
```

Establishes whether the task is taken at all.

- on what [basis](../method/6-admissibility.md#three-questions-before-collecting) this work is lawful
- which specific fact has to be established
- what data is sufficient for that; nothing beyond it is collected
- which [categories are excluded](2-what-stays-out.md) regardless of availability
- a deadline matched to the complexity

**Refused:** private curiosity in place of a professional context. A client who
wants attribution and will accept a guess in its place.

The boundary is set by the basis. A client may state wider limits than they
are entitled to, and those wishes do not move it.

---

## Commissioned report

*Commissioned check only.*

Conclusions in the client's format. [Discrepancies between sources](../method/3-sources.md#discrepancies) recorded with
both values and both dates. A [date of checking](../method/3-sources.md#date-of-checking) against every source. The [limits
of the research](../method/2-verification.md#limitations-of-the-research) as a section of its own. [AI involvement](../method/7-ai-workflow.md) disclosed.
