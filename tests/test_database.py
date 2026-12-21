
from backend.database.database import SessionLocal
from backend.models.conversation import Conversation, Message

db = SessionLocal()

try:
    conversations = db.query(Conversation).all()
    messages = db.query(Message).all()

    print("\nDATABASE TEST")
    print("-------------------------")

    print("Total conversations:", len(conversations))
    print("Total messages:", len(messages))

    print("\nSAVED MESSAGES")
    print("-------------------------")

    for message in messages:
        print(f"{message.role}: {message.content}")

finally:
    db.close()
