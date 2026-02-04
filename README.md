# AI Operations Assistant

GenAI internship assignment submission.

## Architecture
The application works as a multi-agent system orchestrated by a FastAPI backend:
1.  **Planner Agent**: Receives the user query and uses Gemini LLM to break it down into a list of executable steps (JSON format).
2.  **Executor Agent**: Iterates through the plan's steps, dynamically calling the appropriate tools (Weather or GitHub) and accumulating results.
3.  **Verifier Agent**: Takes the original query and the execution results, then uses Gemini LLM to generate a final, natural language summary.

## Integrated APIs
*   **Gemini (Google Generative AI)**: Used for planning and verification.
*   **Open-Meteo API**: Used to fetch current weather data for supported cities.
*   **GitHub Search API**: Used to search for repositories and retrieve details (stars, description).

## Setup Instructions
1.  **Clone/Open** the project folder.
2.  **Create Environment File**:
    Copy `.env.example` to `.env` and add your valid `GEMINI_API_KEY`.
    ```bash
    cp .env.example .env
    # Edit .env and paste your key
    ```
3.  **Install Dependencies**:
    ```bash
    pip install -r requirements.txt
    ```

## Running the Application
Start the FastAPI server:
```bash
python -m uvicorn main:app --reload
```
The server will start at `http://127.0.0.1:8000`.

## Example Prompts
You can test the assistant effectively with these queries (send via POST to `/run`):

1.  **Simple Weather Query**:
    > "What is the weather in London?"

2.  **Simple GitHub Query**:
    > "Find the top 'machine-learning' repo on GitHub."

3.  **Multi-Step Complex Query**:
    > "Find the most popular 'LangChain' repo and tell me the weather in New York."
