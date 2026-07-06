class RecommendationService:

    @staticmethod
    def generate(
        analysis_result: dict,
        compliance_result: dict,
        risk_result: dict
    ):

        recommendations = []

        # -----------------------------
        # Risk-based Recommendations
        # -----------------------------
        overall_risk = risk_result.get("overall_risk", "Low")

        if overall_risk == "High":
            recommendations.append(
                "Immediately review the RBI circular with the Compliance Team."
            )
            recommendations.append(
                "Escalate the circular to Senior Management."
            )

        elif overall_risk == "Medium":
            recommendations.append(
                "Review the circular within the current compliance cycle."
            )

        else:
            recommendations.append(
                "Keep the circular under regular monitoring."
            )

        # -----------------------------
        # Compliance Actions
        # -----------------------------
        actions = compliance_result.get("required_actions", [])

        recommendations.extend(actions)

        # -----------------------------
        # Department Notifications
        # -----------------------------
        departments = compliance_result.get(
            "affected_departments",
            []
        )

        if departments:
            recommendations.append(
                "Notify the affected departments."
            )

        # -----------------------------
        # Effective Date
        # -----------------------------
        effective_date = analysis_result.get(
            "effective_date",
            ""
        )

        if effective_date:
            recommendations.append(
                f"Ensure implementation before {effective_date}."
            )
        else:
            recommendations.append(
                "Monitor RBI notifications for implementation dates."
            )

        # -----------------------------
        # Remove Duplicate Recommendations
        # -----------------------------
        recommendations = list(dict.fromkeys(recommendations))

        return {
            "recommendations": recommendations
        }