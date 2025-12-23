# Input requirement
requirement = "Build an AI chatbot for customer support"

architecture = {
    "Frontend": "Web UI using React or HTML/CSS",
    "Backend": "Flask/FastAPI to handle requests",
    "AI Module": "LLM for response generation",
    "Database": "Store users and chat history",
    "APIs": [
        "/chat",
        "/history",
        "/feedback"
    ],
    "Pseudocode": [
        "Receive user message",
        "Send message to AI model",
        "Generate response",
        "Store conversation",
        "Return response to user"
    ]
}

print("High-Level Requirement:")
print(requirement)

print("\nLow-Level Architecture:")
for key, value in architecture.items():
    print(f"\n{key}:")
    print(value)
