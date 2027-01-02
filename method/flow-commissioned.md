# Commissioned check

[README](../README.md) · [Українська](../uk/method/flow-commissioned.md)

Track A of [How a case runs](flow.md): the opening of a commissioned check
and its report. The rules that run throughout, preparation and steps 1–7 are
shared with identification and stay in flow.md. The route in
reading order is in the [README](../README.md#two-routes-through-the-method);
the working lists are the [person](../checklists/person.md) and
[legal entity](../checklists/legal-entity.md) checklists.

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
    classDef start fill:#e0e7ff,stroke:#4338ca,color:#111
    classDef decide fill:#fef3c7,stroke:#b45309,color:#111
    classDef stop fill:#fee2e2,stroke:#b91c1c,color:#111
    classDef out fill:#dcfce7,stroke:#15803d,color:#111
    class A1 start
    class B1,H1,F1,K1 decide
    class X1 stop
    class O1 out
```

Establishes whether the task is taken at all.

- on what [basis](admissibility.md#three-questions-before-collecting) this work is lawful
- which specific fact has to be established
- what data is sufficient for that; nothing beyond it is collected
- which [categories are excluded](admissibility.md#what-stays-out-of-a-commissioned-check) regardless of availability
- a deadline matched to the complexity
- a written agreement: the basis, the scope, confidentiality, where data is
  held and when it is deleted

> [!WARNING]
> **Refused:** private curiosity in place of a professional context. A client who
> wants attribution and will accept a guess in its place.

The boundary is set by the basis. A client may state wider limits than they
are entitled to, and those wishes do not move it.

---

## Commissioned report

*Commissioned check only.*

The client's format, with a fixed content:

1. the question, and the basis on which it was answered
2. conclusions, each with its [probability](verification.md#probability-scale) and,
   in a separate sentence, its [confidence](verification.md#confidence--separate-from-probability)
3. the findings under them, each marked with one of the
   [three states](verification.md#three-states-of-a-statement), with its source
   and [date of checking](sources.md#date-of-checking)
4. every nil with its [control query](verification.md#the-control-query)
5. [discrepancies between sources](sources.md#discrepancies), with both values and both dates
6. the [versions considered](hypotheses.md#how-it-shows-in-the-work) and why each was ruled out
7. the [limits of the research](verification.md#limitations-of-the-research), as a section of its own
8. [where AI was used](ai-workflow.md)
