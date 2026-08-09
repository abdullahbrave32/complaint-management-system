from dataclasses import dataclass
from datetime import datetime
from typing import Optional


@dataclass
class Complaint:

    complaint_id: Optional[int] = None

    description: str = ""

    location: str = ""

    category: str = "Other"

    priority: str = "Medium"

    status: str = "Open"

    assigned_department: str = "General Services"

    citizen_name: str = ""

    citizen_contact: str = ""

    ai_summary: str = ""

    ai_confidence: float = 0.0

    created_at: str = ""

    resolved_at: Optional[str] = None


    def __post_init__(self):

        if not self.created_at:

            self.created_at = datetime.now().isoformat(
                timespec="seconds"
            )


    def mark_resolved(self):

        self.status = "Resolved"

        self.resolved_at = datetime.now().isoformat(
            timespec="seconds"
        )


    def to_dict(self):

        return self.__dict__.copy()