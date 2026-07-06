class ComplianceService:

    @staticmethod
    def evaluate(analysis_result: dict):

        key_changes = analysis_result.get("key_changes", [])
        departments = analysis_result.get("affected_departments", [])
        actions = analysis_result.get("compliance_actions", [])
        effective_date = analysis_result.get("effective_date", "")

        priority = "Low"
        risk_level = "Low"

        # -----------------------------
        # Rule 1: Priority
        # -----------------------------
        if len(key_changes) >= 3:
            priority = "High"
        elif len(key_changes) >= 1:
            priority = "Medium"

        # -----------------------------
        # Rule 2: Risk Level
        # -----------------------------
        if len(actions) >= 3:
            risk_level = "High"
        elif len(actions) >= 1:
            risk_level = "Medium"

        # -----------------------------
        # Rule 3: Deadline
        # -----------------------------
        if effective_date.strip():
            deadline = effective_date
        else:
            deadline = "Pending RBI Notification"

        # -----------------------------
        # Rule 4: Remove Duplicates
        # -----------------------------
        departments = list(set(departments))
        actions = list(set(actions))

        return {
            "priority": priority,
            "risk_level": risk_level,
            "affected_departments": departments,
            "required_actions": actions,
            "deadline": deadline
        }