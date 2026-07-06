from datetime import datetime


class ReportService:

    @staticmethod
    def generate(
        filename: str,
        analysis_result: dict,
        compliance_result: dict,
        risk_result: dict,
        recommendation_result: dict
    ):

        report = {

            "report_generated_at": datetime.now().strftime(
                "%Y-%m-%d %H:%M:%S"
            ),

            "document": {

                "filename": filename

            },

            "analysis": analysis_result,

            "compliance": compliance_result,

            "risk": risk_result,

            "recommendations": recommendation_result

        }

        return report