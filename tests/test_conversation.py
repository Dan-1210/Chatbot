
from backend.services.conversation_service import conversation_service

# Start a new conversation
conversation = conversation_service.start_conversation()

session_id = conversation["session_id"]

print("Session started:", session_id)

# First message
response1 = conversation_service.send_message(
    session_id,
    "My name is Alex and I am learning Python."
)

print("\nResponse 1:")
print(response1["response"])

# Second message
response2 = conversation_service.send_message(
    session_id,
    "What is my name and what am I learning?"
)

print("\nResponse 2:")
print(response2["response"])
