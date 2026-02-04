from ai_ops_assistant.agents.executor import ExecutorAgent
import json

def test_executor_loop():
    executor = ExecutorAgent()
    
    # Mock a multi-step plan
    mock_plan = {
        "steps": [
            {"tool_name": "get_weather", "arguments": {"city_name": "London"}},
            {"tool_name": "get_weather", "arguments": {"city_name": "New York"}}
        ]
    }
    
    print("Executing Plan:", json.dumps(mock_plan, indent=2))
    results = executor.execute_plan(mock_plan)
    
    print("\nResults:")
    print(json.dumps(results, indent=2))
    
    # Validation
    if len(results) == 2:
        print("\nSUCCESS: Executor returned 2 results.")
    else:
        print(f"\nFAILURE: Executor returned {len(results)} results.")

if __name__ == "__main__":
    test_executor_loop()
