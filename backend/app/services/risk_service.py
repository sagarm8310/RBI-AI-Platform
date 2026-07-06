class RiskService:

    @staticmethod
    def evaluate(compliance_result: dict):

        priority = compliance_result.get("priority", "Low")
        compliance_risk = compliance_result.get("risk_level", "Low")
        departments = compliance_result.get("affected_departments", [])
        actions = compliance_result.get("required_actions", [])

        operational_risk = "Low"
        financial_risk = "Low"
        regulatory_risk = "Low"
        reputation_risk = "Low"

        # -----------------------------
        # Operational Risk
        # -----------------------------
        if len(actions) >= 3:
            operational_risk = "High"
        elif len(actions) >= 1:
            operational_risk = "Medium"

        # -----------------------------
        # Financial Risk
        # -----------------------------
        if priority == "High":
            financial_risk = "High"
        elif priority == "Medium":
            financial_risk = "Medium"

        # -----------------------------
        # Regulatory Risk
        # -----------------------------
        if "Compliance" in " ".join(departments):
            regulatory_risk = "High"
        elif departments:
            regulatory_risk = "Medium"

        # -----------------------------
        # Reputation Risk
        # -----------------------------
        if priority == "High" and operational_risk == "High":
            reputation_risk = "High"
        elif priority == "Medium":
            reputation_risk = "Medium"

        # -----------------------------
        # Overall Risk
        # -----------------------------
        levels = [
            compliance_risk,
            operational_risk,
            financial_risk,
            regulatory_risk,
            reputation_risk
        ]

        if "High" in levels:
            overall_risk = "High"
        elif "Medium" in levels:
            overall_risk = "Medium"
        else:
            overall_risk = "Low"

        return {
            "overall_risk": overall_risk,
            "operational_risk": operational_risk,
            "financial_risk": financial_risk,
            "regulatory_risk": regulatory_risk,
            "reputation_risk": reputation_risk
        }