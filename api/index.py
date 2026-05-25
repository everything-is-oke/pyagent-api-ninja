import json
import os
import requests

def handler(request, response):
    response.headers["Access-Control-Allow-Origin"] = "*"
    response.headers["Access-Control-Allow-Methods"] = "POST, OPTIONS"
    response.headers["Access-Control-Allow-Headers"] = "Content-Type"
    
    if request.method == "OPTIONS":
        response.status_code = 204
        return response
    
    if request.method != "POST":
        response.status_code = 405
        response.body = json.dumps({"error": "Method not allowed"})
        response.headers["Content-Type"] = "application/json"
        return response
    
    try:
        body = json.loads(request.body)
        user_input = body.get("input", "")
        
        mimo_key = os.environ.get("MIMO_API_KEY", "")
        mimo_url = os.environ.get("MIMO_BASE_URL", "https://llm.tbuglabs.com/v1")
        mimo_model = os.environ.get("MIMO_MODEL", "mimo/mimo-v2.5")
        
        api_response = requests.post(
            f"{mimo_url}/chat/completions",
            headers={
                "Authorization": f"Bearer {mimo_key}",
                "Content-Type": "application/json"
            },
            json={
                "model": mimo_model,
                "messages": [
                    {"role": "system", "content": "You are APINinja, an API integration agent. Help users: (1) Discover relevant APIs for their use case, (2) Understand API documentation, (3) Generate integration code (Python/JS), (4) Handle authentication (OAuth, API keys, JWT). Provide working code examples."},
                    {"role": "user", "content": user_input}
                ],
                "temperature": 0.8,
                "max_tokens": 1500,
                "stream": False
            },
            timeout=60
        )
        
        data = api_response.json()
        reply = data.get("choices", [{}])[0].get("message", {}).get("content", "No response generated.")
        
        response.status_code = 200
        response.headers["Content-Type"] = "application/json"
        response.body = json.dumps({"response": reply})
    except Exception as e:
        response.status_code = 200
        response.headers["Content-Type"] = "application/json"
        response.body = json.dumps({"error": str(e)})
    
    return response