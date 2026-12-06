"""Deterministic commitment domain; adapters can wrap this core."""
from dataclasses import dataclass
from datetime import datetime
from enum import StrEnum

class Status(StrEnum):
    PROPOSED = "proposed"
    SCHEDULED = "scheduled"
    ACTIVE = "active"
    COMPLETED = "completed"
    MISSED = "missed"
    RESCHEDULED = "rescheduled"

@dataclass
class Commitment:
    title: str
    due_at: datetime | None = None
    status: Status = Status.PROPOSED

    def schedule(self, due_at: datetime) -> None:
        if self.status not in {Status.PROPOSED, Status.RESCHEDULED}:
            raise ValueError("only proposed commitments can be scheduled")
        self.due_at, self.status = due_at, Status.SCHEDULED

    def complete(self) -> None:
        if self.status not in {Status.SCHEDULED, Status.ACTIVE}:
            raise ValueError("only scheduled or active commitments can complete")
        self.status = Status.COMPLETED

    def miss(self) -> None:
        if self.status not in {Status.SCHEDULED, Status.ACTIVE}:
            raise ValueError("only scheduled or active commitments can be missed")
        self.status = Status.MISSED

    def reschedule(self, due_at: datetime) -> None:
        if self.status is not Status.MISSED:
            raise ValueError("only missed commitments can be rescheduled")
        self.due_at, self.status = due_at, Status.RESCHEDULED
