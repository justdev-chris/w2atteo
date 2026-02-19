import requests
import json
import time

API_KEY = "your-api-key-here"

class AIAgent:
    def __init__(self, name, system_prompt, model="meta-llama/llama-3.2-3b-instruct:free"):
        self.name = name
        self.model = model
        self.messages = [{"role": "system", "content": system_prompt}]
        
    def respond(self, message):
        self.messages.append({"role": "user", "content": message})
        
        # Try different free models if one fails
        models_to_try = [
            "meta-llama/llama-3.2-3b-instruct:free",
            "microsoft/phi-3-mini-128k-instruct:free",
            "google/gemma-2-9b-it:free"
        ]
        
        for model in models_to_try:
            try:
                response = requests.post(
                    "https://openrouter.ai/api/v1/chat/completions",
                    headers={
                        "Authorization": f"Bearer {API_KEY}",
                        "Content-Type": "application/json"
                    },
                    json={
                        "model": model,
                        "messages": self.messages
                    },
                    timeout=30
                )
                
                if response.status_code == 200:
                    reply = response.json()['choices'][0]['message']['content']
                    self.messages.append({"role": "assistant", "content": reply})
                    return reply
                elif response.status_code == 429:
                    print(f"Rate limited on {model}, trying next...")
                    time.sleep(2)
                    continue
                else:
                    print(f"Error {response.status_code} on {model}")
                    
            except Exception as e:
                print(f"Failed on {model}: {e}")
                continue
        
        return "Error: Could not get response from any model"

# Create AIs
ai1 = AIAgent("AI 1", "You're a curious scientist.")
ai2 = AIAgent("AI 2", "You're a thoughtful philosopher.")

# Simple conversation
topic = input("Topic: ")
print(f"\n--- {topic} ---\n")

msg = topic
for i in range(3):  # Just 3 exchanges to avoid rate limits
    print("AI 1: ", end="")
    r1 = ai1.respond(msg)
    print(r1)
    time.sleep(2)
    
    print("AI 2: ", end="")
    r2 = ai2.respond(r1)
    print(r2)
    time.sleep(2)
    
    msg = r2
    print("-" * 30)