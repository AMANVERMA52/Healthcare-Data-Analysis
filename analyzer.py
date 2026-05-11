import requests

class DenialAnalyzer:
    def __init__(self, model_name="llama3:latest"): # Added :latest to match 'ollama pull'
        self.url = "http://localhost:11434/api/generate"
        self.model = model_name

    def get_ai_insight(self, row):
        prompt = f"""
        Context: Expert RCM Analyst.
        Claim: Payer {row['cp_PayerName']}, Procedure {row['cd_ProcedureCode']}, Denial Code {row['pcla_AdjustmentReason']}.
        Task: 1 sentence root cause, 1 sentence recovery action. Max 50 words.
        """
        
        payload = {
            "model": self.model,
            "prompt": prompt,
            "stream": False
        }
        
        try:
            response = requests.post(self.url, json=payload, timeout=60) 
            
            if response.status_code == 200:
                return response.json().get('response', "AI could not generate a response.")
            else:
                return f"Error: Ollama returned status {response.status_code}"
                
        except requests.exceptions.Timeout:
            return "Error: AI took too long to respond. Try running again."
        except Exception as e:
            return f"Error: {str(e)}"