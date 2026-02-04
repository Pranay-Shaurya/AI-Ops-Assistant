from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from dotenv import load_dotenv
from ai_ops_assistant.agents.planner import PlannerAgent
from ai_ops_assistant.agents.executor import ExecutorAgent
from ai_ops_assistant.agents.verifier import VerifierAgent

load_dotenv()

app = FastAPI(title="AI Operations Assistant")

# Initialize Agents
planner = PlannerAgent()
executor = ExecutorAgent()
verifier = VerifierAgent()

class QueryRequest(BaseModel):
    query: str

@app.post("/run")
async def run_query(request: QueryRequest):
    user_query = request.query
    
    # Step 1: Planning
    plan = planner.create_plan(user_query)
    if "error" in plan:
        raise HTTPException(status_code=500, detail=f"Planning failed: {plan['error']}")
    
    # Step 2: Execution
    execution_results = executor.execute_plan(plan)
    
    # Step 3: Verification & Summary
    final_answer = verifier.verify_and_summarize(user_query, execution_results)
    
    return {
        "status": "success",
        "plan": plan,
        "execution_results": execution_results,
        "final_answer": final_answer
    }

@app.get("/")
def read_root():
    return {"message": "Welcome to AI Operations Assistant. Use POST /run to execute queries."}
