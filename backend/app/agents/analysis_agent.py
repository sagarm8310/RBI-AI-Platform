import os
import json
import time
import requests

from dotenv import load_dotenv

load_dotenv("backend/.env")


class AnalysisAgent:

    API_KEY = os.getenv("OPENROUTER_API_KEY")
    MODEL = os.getenv("OPENROUTER_MODEL")
    API_URL = "https://openrouter.ai/api/v1/chat/completions"

    MAX_RETRIES = 3
    RETRY_DELAY = 3  # seconds

    @staticmethod
    def analyze(text: str):

        print(f"\nAnalyzing Chunk ({len(text)} characters)")

        headers = {
            "Authorization": f"Bearer {AnalysisAgent.API_KEY}",
            "Content-Type": "application/json"
        }

        payload = {
            "model": AnalysisAgent.MODEL,
            "messages": [
                {
                    "role": "system",
                    "content": """
You are an expert AI Document Analyst specializing in banking, finance, compliance, technical, academic, and corporate documents.

Analyze the given document and return ONLY valid JSON.

Expected JSON:

{
    "title": "",
    "summary": "",
    "key_changes": [],
    "effective_date": "",
    "affected_departments": [],
    "compliance_actions": []
}

Rules:
- Return ONLY JSON.
- No markdown.
- No explanations.
- Use empty strings or empty lists if information is unavailable.
"""
                },
                {
                    "role": "user",
                    "content": text
                }
            ]
        }

        for attempt in range(1, AnalysisAgent.MAX_RETRIES + 1):

            try:

                print(f"Attempt {attempt}/{AnalysisAgent.MAX_RETRIES}")

                start = time.time()

                response = requests.post(
                    AnalysisAgent.API_URL,
                    headers=headers,
                    json=payload,
                    timeout=120
                )

                elapsed = time.time() - start

                print(f"OpenRouter Response Time: {elapsed:.2f} seconds")

                result = response.json()

                if response.status_code != 200:

                    print(result)

                    if attempt < AnalysisAgent.MAX_RETRIES:
                        print("Retrying...\n")
                        time.sleep(AnalysisAgent.RETRY_DELAY)
                        continue

                    return {
                        "success": False,
                        "status_code": response.status_code,
                        "error": result
                    }

                if "choices" not in result:

                    if attempt < AnalysisAgent.MAX_RETRIES:
                        print("No choices returned. Retrying...\n")
                        time.sleep(AnalysisAgent.RETRY_DELAY)
                        continue

                    return {
                        "success": False,
                        "error": "OpenRouter did not return 'choices'.",
                        "response": result
                    }

                ai_response = result["choices"][0]["message"]["content"]

                try:
                    ai_response = json.loads(ai_response)
                except json.JSONDecodeError:
                    return {
                        "success": False,
                        "error": "AI returned invalid JSON.",
                        "raw_response": ai_response
                    }

                return {
                    "success": True,
                    "model": AnalysisAgent.MODEL,
                    "result": ai_response
                }

            except requests.exceptions.Timeout:

                print("Request timed out.")

                if attempt < AnalysisAgent.MAX_RETRIES:
                    time.sleep(AnalysisAgent.RETRY_DELAY)
                    continue

                return {
                    "success": False,
                    "error": "OpenRouter request timed out."
                }

            except requests.exceptions.RequestException as e:

                if attempt < AnalysisAgent.MAX_RETRIES:
                    time.sleep(AnalysisAgent.RETRY_DELAY)
                    continue

                return {
                    "success": False,
                    "error": str(e)
                }

            except Exception as e:

                return {
                    "success": False,
                    "error": str(e)
                }