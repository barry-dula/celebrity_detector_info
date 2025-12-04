import os
import requests


class QAEngine:
    """AI-powered Q&A engine for celebrity information."""

    def __init__(self):
        self.api_key = os.getenv("GROQ_API_KEY")
        if not self.api_key:
            raise ValueError("GROQ_API_KEY environment variable not set")

        self.api_url = "https://api.groq.com/openai/v1/chat/completions"
        self.model = "llama-3.3-70b-versatile"

    def ask_about_celebrity(self, name: str, question: str) -> str:
        """
        Ask a question about a celebrity.

        Args:
            name: Celebrity name
            question: User's question

        Returns:
            Answer string
        """
        headers = {
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": "application/json"
        }

        prompt = f"""You are an AI assistant with extensive knowledge about celebrities and public figures.

Answer the following question about {name} concisely and accurately:

Question: {question}

Provide factual, helpful information. If you don't have reliable information, say so."""

        payload = {
            "model": self.model,
            "messages": [{"role": "user", "content": prompt}],
            "temperature": 0.5,
            "max_tokens": 512
        }

        try:
            response = requests.post(
                self.api_url,
                headers=headers,
                json=payload,
                timeout=30
            )
            response.raise_for_status()

            return response.json()['choices'][0]['message']['content']

        except requests.exceptions.RequestException as e:
            error_msg = "Sorry, I couldn't find the answer."
            if hasattr(e, 'response') and e.response is not None:
                try:
                    error_detail = e.response.json()
                    error_msg = f"API Error: {error_detail.get('error', {}).get('message', 'Request failed')}"
                except:
                    error_msg = f"API Error: Unable to process request (Status {e.response.status_code})"

            return error_msg

        except (KeyError, IndexError):
            return "Sorry, I received an invalid response from the API."

        except Exception as e:
            return f"Unexpected error: {str(e)}"
