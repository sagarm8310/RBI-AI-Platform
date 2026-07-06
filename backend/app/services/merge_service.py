class MergeService:

    @staticmethod
    def merge(analysis_results: list):

        merged = {
            "title": "",
            "summary": "",
            "key_changes": [],
            "effective_date": "",
            "affected_departments": [],
            "compliance_actions": []
        }

        summaries = []

        for result in analysis_results:

            if not result.get("success"):
                continue

            data = result.get("result", {})

            # Title (take the first non-empty title)
            if not merged["title"] and data.get("title"):
                merged["title"] = data["title"]

            # Collect summaries
            if data.get("summary"):
                summaries.append(data["summary"])

            # Merge key changes
            merged["key_changes"].extend(
                data.get("key_changes", [])
            )

            # Merge departments
            merged["affected_departments"].extend(
                data.get("affected_departments", [])
            )

            # Merge compliance actions
            merged["compliance_actions"].extend(
                data.get("compliance_actions", [])
            )

            # Effective date (take first one found)
            if not merged["effective_date"] and data.get("effective_date"):
                merged["effective_date"] = data["effective_date"]

        # Combine summaries
        merged["summary"] = "\n\n".join(summaries)

        # Remove duplicate values
        merged["key_changes"] = list(set(merged["key_changes"]))
        merged["affected_departments"] = list(set(merged["affected_departments"]))
        merged["compliance_actions"] = list(set(merged["compliance_actions"]))

        return merged