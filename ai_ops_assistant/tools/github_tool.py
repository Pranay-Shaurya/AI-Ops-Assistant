import requests

def search_repos(query: str):
    """
    Searches for GitHub repositories matching the query and returns the top 3 results.
    """
    url = f"https://api.github.com/search/repositories?q={query}&sort=stars&order=desc"
    
    try:
        response = requests.get(url)
        response.raise_for_status()
        data = response.json()
        items = data.get("items", [])[:3]
        
        results = []
        for item in items:
            results.append({
                "name": item.get("name"),
                "description": item.get("description"),
                "stars": item.get("stargazers_count")
            })
            
        return results
    except Exception as e:
        return f"Error searching GitHub: {str(e)}"
