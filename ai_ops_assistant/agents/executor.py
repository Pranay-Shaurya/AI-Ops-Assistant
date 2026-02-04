from ai_ops_assistant.tools.weather_tool import get_weather
from ai_ops_assistant.tools.github_tool import search_repos

class ExecutorAgent:
    def __init__(self):
        self.tools = {
            "get_weather": get_weather,
            "search_repos": search_repos
        }

    def execute_plan(self, plan: dict):
        if "steps" not in plan:
            return [{"error": "Invalid plan format", "plan": plan}]

        results = []
        for step in plan["steps"]:
            tool_name = step.get("tool_name")
            arguments = step.get("arguments", {})
            
            tool_func = self.tools.get(tool_name)
            if tool_func:
                try:
                    # Execute tool with arguments unpacked
                    # Note: Our tools take single arguments based on the spec
                    # get_weather(city_name), search_repos(query)
                    
                    if tool_name == "get_weather":
                        output = tool_func(arguments.get("city_name"))
                    elif tool_name == "search_repos":
                        output = tool_func(arguments.get("query"))
                    else:
                        output = f"Tool '{tool_name}' not configured correctly."
                        
                    results.append({
                        "tool": tool_name,
                        "args": arguments,
                        "output": output
                    })
                except Exception as e:
                    results.append({"tool": tool_name, "error": str(e)})
            else:
                results.append({"error": f"Tool '{tool_name}' not found"})
        
        return results
