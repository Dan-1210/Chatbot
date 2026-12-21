
from backend.services.llm_service import llm_service
from backend.services.session_service import session_service
from backend.database.database import SessionLocal
from backend.models.conversation import Conversation, Message


class ConversationService:

    def start_conversation(self):
        session_id = session_service.create_session()
        return {
            "session_id": session_id,
            "message": "Conversation started successfully."
        }

    def send_message(self, session_id: str, message: str):
        session = session_service.get_session(session_id)

        if session is None:
            raise ValueError("Invalid session ID.")

        parent_id = session["previous_interaction_id"]

        result = llm_service.generate_response(
            message=message,
            previous_interaction_id=parent_id
        )

        db = SessionLocal()
        try:
            db.add(Message(
                conversation_id=session_id,
                role="user",
                content=message,
                parent_interaction_id=parent_id
            ))

            db.add(Message(
                conversation_id=session_id,
                role="assistant",
                content=result["response"]
            ))

            db.commit()

        except Exception:
            db.rollback()
            raise

        finally:
            db.close()

        session_service.update_session(
            session_id,
            result["interaction_id"]
        )

        return {
            "session_id": session_id,
            "response": result["response"]
        }

    def regenerate_response(self, session_id: str):
        db = SessionLocal()

        try:
            conversation = (
                db.query(Conversation)
                .filter(Conversation.id == session_id)
                .first()
            )

            if conversation is None:
                raise ValueError("Conversation not found.")

            last_user_message = (
                db.query(Message)
                .filter(
                    Message.conversation_id == session_id,
                    Message.role == "user"
                )
                .order_by(Message.id.desc())
                .first()
            )

            last_assistant_message = (
                db.query(Message)
                .filter(
                    Message.conversation_id == session_id,
                    Message.role == "assistant"
                )
                .order_by(Message.id.desc())
                .first()
            )

            if last_user_message is None:
                raise ValueError("No message available to regenerate.")

            if last_assistant_message is None:
                raise ValueError("No previous AI response to regenerate.")

            parent_id = last_user_message.parent_interaction_id
            original_prompt = last_user_message.content

            result = llm_service.generate_response(
                message=original_prompt,
                previous_interaction_id=parent_id
            )

            last_assistant_message.content = result["response"]
            db.commit()

            session_service.update_session(
                session_id,
                result["interaction_id"]
            )

            return {
                "session_id": session_id,
                "response": result["response"],
                "message": "Response regenerated successfully."
            }

        except Exception:
            db.rollback()
            raise

        finally:
            db.close()

    def get_all_conversations(self):
        db = SessionLocal()
        try:
            conversations = (
                db.query(Conversation)
                .order_by(Conversation.created_at.desc())
                .all()
            )

            result = []

            for conversation in conversations:
                first_message = (
                    db.query(Message)
                    .filter(
                        Message.conversation_id == conversation.id,
                        Message.role == "user"
                    )
                    .order_by(Message.created_at.asc(), Message.id.asc())
                    .first()
                )

                title = (
                    first_message.content.strip()
                    if first_message else "New conversation"
                )

                if len(title) > 35:
                    title = title[:35].rstrip() + "..."

                result.append({
                    "session_id": conversation.id,
                    "title": title,
                    "created_at": conversation.created_at.isoformat()
                })

            return result
        finally:
            db.close()

    def get_conversation_messages(self, session_id: str):
        db = SessionLocal()
        try:
            conversation = (
                db.query(Conversation)
                .filter(Conversation.id == session_id)
                .first()
            )

            if conversation is None:
                raise ValueError("Conversation not found.")

            messages = (
                db.query(Message)
                .filter(Message.conversation_id == session_id)
                .order_by(Message.created_at.asc(), Message.id.asc())
                .all()
            )

            return [
                {
                    "role": message.role,
                    "content": message.content,
                    "created_at": message.created_at.isoformat()
                }
                for message in messages
            ]
        finally:
            db.close()

    def delete_conversation(self, session_id: str):
        db = SessionLocal()
        try:
            conversation = (
                db.query(Conversation)
                .filter(Conversation.id == session_id)
                .first()
            )

            if conversation is None:
                raise ValueError("Conversation not found.")

            db.delete(conversation)
            db.commit()

            return {
                "message": "Conversation deleted successfully.",
                "session_id": session_id
            }
        except Exception:
            db.rollback()
            raise
        finally:
            db.close()

    def delete_empty_conversations(self):
        db = SessionLocal()
        try:
            deleted_count = (
                db.query(Conversation)
                .filter(~Conversation.messages.any())
                .delete(synchronize_session=False)
            )

            db.commit()

            return {
                "message": "Empty conversations deleted successfully.",
                "deleted_count": deleted_count
            }
        except Exception:
            db.rollback()
            raise
        finally:
            db.close()


conversation_service = ConversationService()
