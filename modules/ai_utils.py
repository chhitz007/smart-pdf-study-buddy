from dotenv import load_dotenv
import os
import google.generativeai as genai

# Load API key
load_dotenv()
genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

# Reusable Gemini model
model = genai.GenerativeModel("gemini-1.5-flash-latest")

def ask_gemini(prompt: str) -> str:
    """Send prompt to Gemini and return response text"""
    try:
        response = model.generate_content(prompt)
        return response.text.strip()
    except Exception as e:
        return f"Error: {str(e)}"

def generate_summary(text: str) -> str:
    """Summarize extracted PDF text into clear, concise points"""
    prompt = f"Summarize the following text into clear, concise points:\n\n{text}"
    return ask_gemini(prompt)

def generate_flashcards(text: str, num_cards: int = 5) -> str:
    """Generate flashcards in Q&A format"""
    prompt = f"Create {num_cards} flashcards (Question & Answer format) from this text:\n\n{text}"
    return ask_gemini(prompt)
