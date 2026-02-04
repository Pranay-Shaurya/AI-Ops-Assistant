from ai_ops_assistant.llm.llm_client import GeminiClient

class VerifierAgent:
    def __init__(self):
        self.client = GeminiClient()

    def verify_and_summarize(self, user_query: str, execution_results: list):
        prompt = f"""User Query: {user_query}
Execution Results: {execution_results}

Based on the execution results, provide a final natural language answer to the user query.
Summarize the findings clearly.
"""
        return self.client.generate_text(prompt)
