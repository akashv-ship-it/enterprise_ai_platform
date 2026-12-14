from app.database.connection import SessionLocal
from app.database.models import Conversation


class ConversationMemory:

    def save_message(self, session_id, role, message):

        db = SessionLocal()

        try:
            conversation = Conversation(
                session_id=session_id,
                role=role,
                message=message
            )

            db.add(conversation)
            db.commit()

        finally:
            db.close()

    def get_history(self, session_id, limit=10):

        db = SessionLocal()

        try:
            messages = (
                db.query(Conversation)
                .filter(Conversation.session_id == session_id)
                .order_by(Conversation.created_at.desc())
                .limit(limit)
                .all()
            )

            return [
                {
                    "role": message.role,
                    "message": message.message
                }
                for message in reversed(messages)
            ]

        finally:
            db.close()