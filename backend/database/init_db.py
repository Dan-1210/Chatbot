
from sqlalchemy import inspect, text
from backend.database.database import Base, engine
from backend.models.conversation import Conversation, Message


def init_db():
    Base.metadata.create_all(bind=engine)

    inspector = inspect(engine)
    columns = [
        column["name"]
        for column in inspector.get_columns("messages")
    ]

    if "parent_interaction_id" not in columns:
        with engine.begin() as connection:
            connection.execute(
                text(
                    "ALTER TABLE messages "
                    "ADD COLUMN parent_interaction_id VARCHAR"
                )
            )

    print("Database tables and migrations completed successfully!")


if __name__ == "__main__":
    init_db()

