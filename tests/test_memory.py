
from backend.services.llm_service import llm_service

# First message
first = llm_service.generate_response(
    "My favourite programming language is Python."
)

print("First response:")
print(first["response"])

# Second message, continuing the same conversation
second = llm_service.generate_response(
    "What is my favourite programming language?",
    previous_interaction_id=first["interaction_id"]
)

print("\nSecond response:")
print(second["response"])

