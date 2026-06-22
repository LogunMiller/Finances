import requests
from config import OLLAMA_MODEL, OLLAMA_HOST, TIMEOUT_SECONDS

class LocalAIAnalyzer:
    # Notice we replace the hardcoded strings with the config variables
    def __init__(self, model_name=OLLAMA_MODEL, host=OLLAMA_HOST):
        self.model_name = model_name
        self.endpoint = f"{host}/api/generate"
        self.timeout = TIMEOUT_SECONDS

    def analyze_spending(self, balance: float, income: float, spend: float, breakdown: dict) -> str:
        # prompt logic
        system_prompt = (
            "You are a strict, pragmatic offline financial analyst. Provide concise, "
            "actionable feedback based on the raw ledger data provided. Avoid fluff."
        )
        
        user_prompt = f"""
        Current Account Balance: ${balance:.2f}
        Total Income (Period): ${income:.2f}
        Total Expenses (Period): ${spend:.2f}
        
        Expense Breakdown by Label:
        breakdown_str = "\n".join([f"- {label}: ${amt:.2f}" for label, amt in breakdown.items()])
        
        Please provide:
        1. A 2-sentence risk assessment of current spending vs income.
        2. One concrete strategic adjustment for next month based heavily on the top 3 expense categories.
        """

        payload = {
            "model": self.model_name,
            "prompt": f"{system_prompt}\n\n{user_prompt}",
            "stream": False
        }

        try:
            # Added a timeout so it doesn't hang forever if the server is frozen
            response = requests.post(self.endpoint, json=payload, timeout=10)
            
            # Catch HTTP errors (like the 404 we saw earlier)
            response.raise_for_status() 
            return response.json().get("response", "No response content received.")
            
        except requests.exceptions.ConnectionError:
            return "[ERROR] Could not connect to Ollama. Did you run `ollama serve`?"
        except requests.exceptions.Timeout:
            return "[ERROR] The local AI took too long to respond. Check your system resources."
        except requests.exceptions.HTTPError as e:
            return f"[ERROR] AI Engine returned an error: {e}"
