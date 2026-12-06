# Architecture

## Boundaries

```mermaid
flowchart TB
  Input[Input adapter] --> Intent[Intent parser]
  Intent --> Domain[Commitment domain]
  Domain --> Store[Store port]
  Store --> Scheduler[Scheduler port]
  Scheduler --> Notify[Notification port]
  Domain --> Report[Performance report]
```

The domain layer is deterministic and testable. LLMs may propose structure, but the domain validates dates, status transitions, dependencies, and duplicate tasks before persistence.

## Commitment lifecycle

```mermaid
stateDiagram-v2
  [*] --> proposed
  proposed --> scheduled
  proposed --> needs_clarification
  needs_clarification --> proposed
  scheduled --> active
  active --> completed
  active --> missed
  missed --> rescheduled
  rescheduled --> scheduled
```

## Privacy model

Personal text and voice remain in the user's storage. Adapters receive only the minimum task fields needed for an operation. Notifications require explicit configuration and are never sent by the core domain.
