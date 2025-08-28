# modules/quiz_generator.py
import re
from modules.ai_utils import ask_gemini

def generate_quiz(text, num_questions=5):
    """
    Generate quiz questions from extracted text using Gemini.
    Returns a list of dicts with structure:
    [
        {
            "question": "...",
            "options": ["...", "...", "...", "..."],
            "answer": "B"
        },
        ...
    ]
    """
    if not text or text.isspace():
        return []

    prompt = f"""
    Create {num_questions} multiple-choice quiz questions from the following text.
    Format each question exactly like this:

    Q: <question text>
    A) option1
    B) option2
    C) option3
    D) option4
    Correct Answer: <A/B/C/D>

    Text: {text}
    """

    try:
        response = ask_gemini(prompt)
        if not response:
            return []

        # Parse response into structured quiz
        quiz = []
        question_blocks = re.split(r"\n(?=Q:)", response.strip())
        
        for block in question_blocks:
            q_match = re.search(r"Q:\s*(.*)", block)
            opts = re.findall(r"[A-D]\)\s*(.*)", block)
            ans_match = re.search(r"Correct Answer:\s*([A-D])", block)

            if q_match and opts and ans_match:
                quiz.append({
                    "question": q_match.group(1).strip(),
                    "options": [o.strip() for o in opts],
                    "answer": ans_match.group(1).strip()
                })

        return quiz

    except Exception as e:
        return [{"error": f"Error generating quiz: {e}"}]
