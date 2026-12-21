
from backend.services.llm_service import llm_service

try:
    response = llm_service.generate_response(
        "Explain Generative AI in simple words."
    )

    print("\nGemini Response:")
    print(response)

except Exception as error:
    print("\nGemini connection failed:")
    print(error)
