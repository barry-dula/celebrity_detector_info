import os
import base64
import requests
from typing import Tuple


class CelebrityDetector:
    """AI-powered celebrity detection using vision-language models."""

    def __init__(self):
        self.api_key = os.getenv("GROQ_API_KEY")
        if not self.api_key:
            raise ValueError("GROQ_API_KEY environment variable not set")

        self.api_url = "https://api.groq.com/openai/v1/chat/completions"
        self.model = "meta-llama/llama-4-maverick-17b-128e-instruct"

    def identify(self, image_bytes: bytes) -> Tuple[str, str]:
        """
        Identify a celebrity from image bytes.

        Args:
            image_bytes: Raw image data in bytes

        Returns:
            Tuple of (detailed_info, celebrity_name)
        """
        encoded_image = base64.b64encode(image_bytes).decode()

        headers = {
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": "application/json"
        }

        payload = {
            "model": self.model,
            "messages": [
                {
                    "role": "user",
                    "content": [
                        {
                            "type": "text",
                            "text": """You are a celebrity and public figure recognition expert AI.

Analyze the person in this image and determine if they are a publicly known figure (celebrity, politician, athlete, influencer, public personality, etc.).

If you recognize them as a public figure, respond in this format:
- **Full Name**:
- **Profession**:
- **Nationality**:
- **Famous For**:
- **Social Media Presence**: [mention if they're known to be active on major platforms]
- **Top Achievements**:

If you do NOT recognize them as a public figure, or if this appears to be a private individual, respond only with: "Not a recognized public figure"

IMPORTANT: Only identify people who are already public figures. Do not attempt to identify private individuals.
"""
                        },
                        {
                            "type": "image_url",
                            "image_url": {
                                "url": f"data:image/jpeg;base64,{encoded_image}"
                            }
                        }
                    ]
                }
            ],
            "temperature": 0.3,
            "max_tokens": 1024
        }

        try:
            response = requests.post(
                self.api_url,
                headers=headers,
                json=payload,
                timeout=30
            )
            response.raise_for_status()

            result = response.json()['choices'][0]['message']['content']
            name = self._extract_name(result)

            return result, name

        except requests.exceptions.RequestException as e:
            error_msg = f"API request failed: {str(e)}"
            if hasattr(e, 'response') and e.response is not None:
                try:
                    error_detail = e.response.json()
                    error_msg = f"API Error: {error_detail.get('error', {}).get('message', str(e))}"
                except:
                    error_msg = f"API Error (Status {e.response.status_code}): {e.response.text[:200]}"

            return error_msg, "Unknown"

        except (KeyError, IndexError) as e:
            return f"Invalid API response format: {str(e)}", "Unknown"

        except Exception as e:
            return f"Unexpected error: {str(e)}", "Unknown"

    def _extract_name(self, content: str) -> str:
        """Extract celebrity name from the API response."""
        for line in content.splitlines():
            line_lower = line.lower().strip()
            if line_lower.startswith("- **full name**:"):
                # Split on first colon and get everything after it
                parts = line.split(":", 1)
                if len(parts) > 1:
                    return parts[1].strip()

        return "Unknown"
