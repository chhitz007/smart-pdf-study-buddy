import streamlit as st
from modules.pdf_utils import extract_text_from_pdf
from modules.quiz_generator import generate_quiz
from modules.ai_utils import generate_summary, generate_flashcards

# Streamlit settings
st.set_page_config(page_title="📘 PDF Learning Assistant", layout="wide")

st.title("📘 PDF Learning Assistant with Gemini")
st.write("Upload a PDF and generate a **Summary**, **Flashcards**, or a **Quiz** from it.")

# Step 1: Upload PDF
uploaded_pdf = st.file_uploader("Upload your PDF file", type=["pdf"])

if uploaded_pdf is not None:
    st.success("✅ PDF uploaded successfully!")

    # Step 2: Extract text
    with st.spinner("🔍 Extracting text from PDF..."):
        extracted_text = extract_text_from_pdf(uploaded_pdf)

    if extracted_text:
        st.subheader("📄 Extracted Text (Preview)")
        st.write(extracted_text[:1000] + "..." if len(extracted_text) > 1000 else extracted_text)

        # Tabs for different features
        tab1, tab2, tab3 = st.tabs(["📑 Summary", "🎴 Flashcards", "📝 Quiz"])

        # -------- Summary Tab --------
        with tab1:
            if st.button("Generate Summary", key="summary_btn"):
                with st.spinner("✨ Generating summary..."):
                    st.session_state["summary"] = generate_summary(extracted_text)

            if "summary" in st.session_state:
                st.subheader("📑 Summary")
                st.markdown(st.session_state["summary"])
                st.download_button("⬇️ Download Summary", st.session_state["summary"], file_name="summary.txt")

        # -------- Flashcards Tab --------
        with tab2:
            num_cards = st.slider("How many flashcards?", 3, 15, 5)
            if st.button("Generate Flashcards", key="flashcards_btn"):
                with st.spinner("🃏 Generating flashcards..."):
                    st.session_state["flashcards"] = generate_flashcards(extracted_text, num_cards)

            if "flashcards" in st.session_state:
                st.subheader("🎴 Flashcards")
                st.markdown(st.session_state["flashcards"])
                st.download_button("⬇️ Download Flashcards", st.session_state["flashcards"], file_name="flashcards.txt")

        # -------- Quiz Tab --------
        with tab3:
            num_questions = st.slider("How many quiz questions?", 3, 10, 5)
            if st.button("Generate Quiz", key="quiz_btn"):
                with st.spinner("📝 Generating quiz..."):
                    st.session_state["quiz"] = generate_quiz(extracted_text, num_questions)

            if "quiz" in st.session_state:
                st.subheader("📝 Quiz")
                for i, q in enumerate(st.session_state["quiz"], 1):
                    st.markdown(f"**Q{i}. {q['question']}**")
                    for j, opt in enumerate(q["options"], start=1):
                        st.markdown(f"{chr(64+j)}) {opt}")
                    st.markdown(f"✅ Correct Answer: {q['answer']}")
                    st.markdown("---")

                # Prepare text for download
                quiz_text = "\n\n".join(
                    [
                        f"Q{i}. {q['question']}\n" +
                        "\n".join([f"{chr(64+j)}) {opt}" for j, opt in enumerate(q['options'], start=1)]) +
                        f"\nCorrect Answer: {q['answer']}"
                        for i, q in enumerate(st.session_state["quiz"], 1)
                    ]
                )
                st.download_button("⬇️ Download Quiz", quiz_text, file_name="quiz.txt")

    else:
        st.error("❌ No text could be extracted from the PDF.")
else:
    st.info("📂 Please upload a PDF to get started.")


