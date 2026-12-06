# Marom AI Agent

Local-first commitment planning core. It turns text into explicit tasks, schedules reminders, tracks completion, and produces performance summaries. Telegram, voice, MCP and storage adapters are replaceable boundaries.

```mermaid
flowchart LR
  I[Text or voice adapter] --> N[Intent normalizer]
  N --> P[Planner]
  P --> S[(Task store)]
  S --> R[Reminder scheduler]
  S --> M[Performance report]
  R --> O[Notification adapter]
```

The public release contains no personal plans, voice recordings, bot tokens, chat IDs, account identifiers, or private database.
