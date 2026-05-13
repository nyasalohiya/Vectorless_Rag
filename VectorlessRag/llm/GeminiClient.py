import google.generativeai as genai

from VectorlessRag.core.config import api_key

if not api_key:
    raise ValueError(
        "GOOGLE_API_KEY not found in .env file"
    )

genai.configure(api_key=api_key)

model = genai.GenerativeModel(
    "gemini-3-flash-preview"
)


def ask_gemini(prompt: str):

    response = model.generate_content(
        prompt
    )

    return response.text