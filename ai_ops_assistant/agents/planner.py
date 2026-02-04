from ai_ops_assistant.llm.llm_client import GeminiClient
import json

class PlannerAgent:
    def __init__(self):
        self.client = GeminiClient()

    def create_plan(self, user_query: str):
        prompt = f"""You are a Planner. Available tools: [get_weather, search_repos].
Break the task: '{user_query}' into steps.
Output a JSON object with a key 'steps' containing a list of objects with 'tool_name' and 'arguments'.
Example:
Task: "Get weather in Delhi and find python repos"
OUTPUT:
{{
  "steps": [
    {{"tool_name": "get_weather", "arguments": {{"city_name": "Delhi"}}}},
    {{"tool_name": "search_repos", "arguments": {{"query": "python"}}}}
  ]
}}
"""
        response = self.client.generate_json(prompt)
        try:
            return json.loads(response)
        except json.JSONDecodeError:
            return {"error": "Failed to parse plan", "raw_response": response}
