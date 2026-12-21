
from backend.services.session_service import session_service

# Create two separate conversations
session1 = session_service.create_session()
session2 = session_service.create_session()

print("Session 1:", session1)
print("Session 2:", session2)

# Check whether they are different
print("\nAre sessions different?", session1 != session2)

# Update the first session
session_service.update_session(
    session1,
    "test_interaction_123"
)

# Retrieve session details
print("\nSession 1 details:")
print(session_service.get_session(session1))

print("\nSession 2 details:")
print(session_service.get_session(session2))
