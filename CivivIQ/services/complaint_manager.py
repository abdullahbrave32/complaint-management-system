from datetime import datetime
import uuid


class ComplaintManager:

    def __init__(self, database_manager, ai_service):

        self.database = database_manager
        self.ai_service = ai_service

    # ==================================================
    # CREATE COMPLAINT
    # ==================================================

    def create_complaint(
        self,
        description,
        location,
        citizen_name="Anonymous",
        citizen_contact="",
        date=None
    ):

        # -----------------------------
        # Validate description
        # -----------------------------

        if not description:
            raise ValueError(
                "Complaint description is required."
            )

        description = description.strip()

        if len(description) < 10:
            raise ValueError(
                "Complaint must contain at least 10 characters."
            )

        # -----------------------------
        # Validate location
        # -----------------------------

        if not location:
            raise ValueError(
                "Complaint location is required."
            )

        location = location.strip()

        # -----------------------------
        # Citizen information
        # -----------------------------

        if not citizen_name:
            citizen_name = "Anonymous"

        citizen_name = citizen_name.strip()

        if citizen_contact:
            citizen_contact = citizen_contact.strip()

        # -----------------------------
        # Complaint ID
        # -----------------------------

        complaint_id = (
            "CIV-"
            + datetime.now().strftime("%Y%m%d")
            + "-"
            + uuid.uuid4().hex[:6].upper()
        )

        # -----------------------------
        # Date
        # -----------------------------

        if date is None:

            date = datetime.now().strftime(
                "%Y-%m-%d %H:%M:%S"
            )

        # ==================================================
        # AI ANALYSIS
        # ==================================================

        ai_result = self.ai_service.analyze(
            description
        )

        # ==================================================
        # CREATE COMPLAINT
        # ==================================================

        complaint = {

            "complaint_id":
                complaint_id,

            "citizen_name":
                citizen_name,

            "citizen_contact":
                citizen_contact,

            "description":
                description,

            "category":
                ai_result.get(
                    "category",
                    "Other"
                ),

            "priority":
                ai_result.get(
                    "priority",
                    "Medium"
                ),

            "location":
                location,

            "date":
                date,

            "status":
                "Open",

            "assigned_department":
                ai_result.get(
                    "department",
                    "General Services"
                ),

            "ai_summary":
                ai_result.get(
                    "summary",
                    description[:150]
                ),

            "ai_confidence":
                ai_result.get(
                    "confidence",
                    0
                )
        }

        # ==================================================
        # SAVE TO DATABASE
        # ==================================================

        self.database.add_complaint(
            complaint
        )

        return complaint

    # ==================================================
    # GET ALL COMPLAINTS
    # ==================================================

    def get_all_complaints(self):

        return self.database.get_all_complaints()

    # ==================================================
    # GET SINGLE COMPLAINT
    # ==================================================

    def get_complaint(
        self,
        complaint_id
    ):

        return self.database.get_complaint(
            complaint_id
        )

    # ==================================================
    # UPDATE STATUS
    # ==================================================

    def update_status(
        self,
        complaint_id,
        status
    ):

        allowed_statuses = [

            "Open",
            "Assigned",
            "In Progress",
            "Resolved"
        ]

        if status not in allowed_statuses:

            raise ValueError(
                "Invalid complaint status."
            )

        self.database.update_status(
            complaint_id,
            status
        )

    # ==================================================
    # DELETE COMPLAINT
    # ==================================================

    def delete_complaint(
        self,
        complaint_id
    ):

        self.database.delete_complaint(
            complaint_id
        )

    # ==================================================
    # SEARCH COMPLAINTS
    # ==================================================

    def search_complaints(
        self,
        keyword=""
    ):

        complaints = (
            self.database.get_all_complaints()
        )

        if not keyword:

            return complaints

        keyword = keyword.lower()

        results = []

        for complaint in complaints:

            searchable_text = " ".join([

                str(
                    complaint.get(
                        "complaint_id",
                        ""
                    )
                ),

                str(
                    complaint.get(
                        "citizen_name",
                        ""
                    )
                ),

                str(
                    complaint.get(
                        "description",
                        ""
                    )
                ),

                str(
                    complaint.get(
                        "category",
                        ""
                    )
                ),

                str(
                    complaint.get(
                        "priority",
                        ""
                    )
                ),

                str(
                    complaint.get(
                        "location",
                        ""
                    )
                ),

                str(
                    complaint.get(
                        "status",
                        ""
                    )
                ),

                str(
                    complaint.get(
                        "assigned_department",
                        ""
                    )
                )
            ]).lower()

            if keyword in searchable_text:

                results.append(
                    complaint
                )

        return results

    # ==================================================
    # FILTER COMPLAINTS
    # ==================================================

    def filter_complaints(
        self,
        category=None,
        priority=None,
        status=None,
        location=None
    ):

        complaints = (
            self.database.get_all_complaints()
        )

        results = []

        for complaint in complaints:

            if (
                category
                and category != "All"
                and complaint.get("category")
                != category
            ):

                continue

            if (
                priority
                and priority != "All"
                and complaint.get("priority")
                != priority
            ):

                continue

            if (
                status
                and status != "All"
                and complaint.get("status")
                != status
            ):

                continue

            if (
                location
                and location.lower()
                not in complaint.get(
                    "location",
                    ""
                ).lower()
            ):

                continue

            results.append(
                complaint
            )

        return results