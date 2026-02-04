import google.generativeai as genai
import os
from dotenv import load_dotenv

# Load environment variables to ensure key is available
load_dotenv()

class GeminiClient:
    def __init__(self):
        api_key = os.getenv("GEMINI_API_KEY")
        if not api_key:
            raise ValueError("GEMINI_API_KEY not found in environment variables")
        genai.configure(api_key=api_key)
        self.model = genai.GenerativeModel('gemini-flash-latest')

    def generate_text(self, prompt: str) -> str:
        try:
            response = self.model.generate_content(prompt)
            return response.text
        except Exception as e:
            return f"Error generating text: {str(e)}"

    def generate_json(self, prompt: str) -> str:
        try:
            json_prompt = f"{prompt}\n\nReturn ONLY valid JSON. Do not include markdown formatting like ```json ... ```."
            response = self.model.generate_content(json_prompt)
            cleaned_text = response.text.replace("```json", "").replace("```", "").strip()
            return cleaned_text
        except Exception as e:
            return f"{{\"error\": \"Error generating JSON: {str(e)}\"}}"
