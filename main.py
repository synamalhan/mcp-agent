import requests

# Map of service names to endpoints
MCP_SERVICES = {
    "profanity": "http://localhost:5001/check",
    "sentiment": "http://localhost:5002/analyze",
    "toxicity": "http://localhost:5003/evaluate"
}

def should_check_profanity(text):
    return any(word in text.lower() for word in ["badword", "hate", "stupid"])

def should_check_sentiment(text):
    return "feel" in text.lower() or "love" in text.lower() or "good" in text.lower()

def should_check_toxicity(text):
    return any(word in text.lower() for word in ["kill", "die", "trash"])

def route_request(text):
    selected_services = []
    if should_check_profanity(text):
        selected_services.append("profanity")
    if should_check_sentiment(text):
        selected_services.append("sentiment")
    if should_check_toxicity(text):
        selected_services.append("toxicity")
    return selected_services

def call_service(service_name, text):
    url = MCP_SERVICES[service_name]
    try:
        res = requests.post(url, json={"text": text}, timeout=3)
        return res.json()
    except Exception as e:
        return {"error": str(e)}

def main():
    print("Smart MCP Agent (Type 'exit' to quit)\n")
    while True:
        user_input = input("Enter message: ").strip()
        if user_input.lower() == "exit":
            break

        services = route_request(user_input)
        if not services:
            print("No analysis needed for this input.\n")
            continue

        print("Analyzing input with:", ", ".join(services))
        results = {}
        for service in services:
            results[service] = call_service(service, user_input)

        print("\n=== Results ===")
        for service, result in results.items():
            print(f"{service.capitalize()}: {result}")
        print()

if __name__ == "__main__":
    main()
