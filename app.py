import requests
import json
import time

# we r using openrouter for it so get a key
API_KEY = "your-api-key-here"  # Get one from https://openrouter.ai/keys

class AIAgent:
    def __init__(self, name, system_prompt, model="meta-llama/llama-3.2-3b-instruct:free"):
        self.name = name
        self.model = model
        self.messages = [{"role": "system", "content": system_prompt}]
        
    def respond(self, message):
        self.messages.append({"role": "user", "content": message})
        
        response = requests.post(
            "https://openrouter.ai/api/v1/chat/completions",
            headers={
                "Authorization": f"Bearer {API_KEY}",
                "Content-Type": "application/json"
            },
            json={
                "model": self.model,
                "messages": self.messages
            }
        )
        
        if response.status_code == 200:
            reply = response.json()['choices'][0]['message']['content']
            self.messages.append({"role": "assistant", "content": reply})
            return reply
        else:
            return f"Error: {response.status_code}"

# Create two AIs
ai1 = AIAgent("AI 1", "You're a curious scientist who asks questions.")
ai2 = AIAgent("AI 2", "You're a thoughtful philosopher who gives deep answers.")

# Start conversation
topic = input("Enter a topic for them to discuss: ")

print(f"\n--- Conversation about: {topic} ---\n")

message = topic
for i in range(5):  # 5 exchanges
    # AI 1 speaks
    print(f"AI 1: ", end="")
    response1 = ai1.respond(message)
    print(response1)
    time.sleep(1)
    
    # AI 2 responds
    print(f"AI 2: ", end="")
    response2 = ai2.respond(response1)
    print(response2)
    time.sleep(1)
    
    message = response2
    print("-" * 50)
