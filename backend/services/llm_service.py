
from google import genai
from backend.config import settings


class LLMService:

    def __init__(self):
        self.client = genai.Client(
            api_key=settings.GEMINI_API_KEY
        )

    def generate_response(
        self,
        message: str,
        previous_interaction_id: str = None
    ):

        interaction = self.client.interactions.create(
            model=settings.MODEL_NAME,
            input=message,
            previous_interaction_id=previous_interaction_id,
            system_instruction=(
                "You are a helpful, intelligent, and friendly "
                "Generative AI assistant. "
                "Provide accurate, clear, and useful answers. "
                "Understand the conversation context and "
                "respond naturally to follow-up questions."
            )
        )

        return {
            "response": interaction.output_text,
            "interaction_id": interaction.id
        }


llm_service = LLMService()

