
import uuid

from backend.database.database import SessionLocal
from backend.models.conversation import Conversation


class SessionService:

    def create_session(self):

        db = SessionLocal()

        try:
            session_id = str(uuid.uuid4())

            conversation = Conversation(
                id=session_id,
                previous_interaction_id=None
            )

            db.add(conversation)
            db.commit()

            return session_id

        finally:
            db.close()


    def get_session(self, session_id: str):

        db = SessionLocal()

        try:
            conversation = (
                db.query(Conversation)
                .filter(Conversation.id == session_id)
                .first()
            )

            if conversation is None:
                return None

            return {
                "session_id": conversation.id,
                "previous_interaction_id": (
                    conversation.previous_interaction_id
                )
            }

        finally:
            db.close()


    def update_session(
        self,
        session_id: str,
        interaction_id: str
    ):

        db = SessionLocal()

        try:
            conversation = (
                db.query(Conversation)
                .filter(Conversation.id == session_id)
                .first()
            )

            if conversation is None:
                return False

            conversation.previous_interaction_id = interaction_id

            db.commit()

            return True

        finally:
            db.close()


session_service = SessionService()
