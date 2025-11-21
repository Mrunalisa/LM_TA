import streamlit as st
from transformers import AutoTokenizer, AutoModelForSeq2SeqLM
import PyPDF2
import io

# -------------------- FIXED PDF EXTRACT FUNCTION --------------------
def extract_text_from_pdf(uploaded_pdf):
    try:
        file_bytes = uploaded_pdf.read()
        pdf_reader = PyPDF2.PdfReader(io.BytesIO(file_bytes))
        text = ""
        for page in pdf_reader.pages:
            extracted = page.extract_text()
            if extracted:
                text += extracted
        return text
    except Exception as e:
        return f"PDF read error: {e}"


# -------------------- SCREENING LOGIC --------------------
def screen_resume(resume_text, jd_text):
    resume_words = set(resume_text.lower().split())
    jd_words = set(jd_text.lower().split())
    if len(jd_words) == 0:
        return 0, "Invalid Job Description"
    matches = resume_words.intersection(jd_words)
    score = int(len(matches) / len(jd_words) * 100)
    decision = "Suitable for next round" if score >= 40 else "Not suitable"
    return score, decision

# -------------------- LOAD MODEL --------------------
tokenizer = AutoTokenizer.from_pretrained("t5-small")
model = AutoModelForSeq2SeqLM.from_pretrained("t5-small")

# -------------------- FAQ DATA --------------------
faq_data = [
    {"question": "working hours", "answer": "Working hours are 9 AM to 6 PM."},
    {"question": "salary", "answer": "Salary depends on candidate experience."},
    {"question": "interview rounds", "answer": "There are 2–3 rounds including HR and technical."}
]

def answer_faq(question):
    # 1. Predefined FAQ (exact match)
    for item in faq_data:
        if item["question"].lower() in question.lower():
            return item["answer"]

    # 2. AI answer using T5
    prompt = f"Answer this HR question: {question}"
    encoded = tokenizer(prompt, return_tensors="pt")
    output = model.generate(**encoded, max_length=50)
    return tokenizer.decode(output[0], skip_special_tokens=True)

# -------------------- STREAMLIT UI --------------------
st.set_page_config(page_title="HR Support System", layout="wide")
st.title("🤖 HR Support System using Language Models")
st.write("Upload Resume & Job Description or Ask HR FAQs below.")

tab1, tab2 = st.tabs(["📄 Resume Screening", "💬 HR FAQ Bot"])

# -------------------- TAB 1: RESUME SCREENING --------------------
with tab1:
    st.header("📄 Resume Screening Tool")

    resume_file = st.file_uploader("Upload Resume (PDF or TXT)", type=["pdf", "txt"])
    jd_file = st.file_uploader("Upload Job Description (PDF or TXT)", type=["pdf", "txt"])

    if st.button("Run Screening"):
        if resume_file and jd_file:
            # Resume extraction
            if resume_file.type == "application/pdf":
                resume_text = extract_text_from_pdf(resume_file)
            else:
                resume_text = resume_file.read().decode("utf-8")

            # JD extraction
            if jd_file.type == "application/pdf":
                jd_text = extract_text_from_pdf(jd_file)
            else:
                jd_text = jd_file.read().decode("utf-8")

            score, decision = screen_resume(resume_text, jd_text)

            st.subheader("🔍 Screening Result")
            st.write(f"**Match Score:** {score}%")
            st.write(f"**Decision:** {decision}")
        else:
            st.warning("Please upload both files ✔")

# -------------------- TAB 2: HR FAQ BOT --------------------
with tab2:
    st.header("💬 HR FAQ Chatbot")
    question = st.text_input("Ask any HR-related question:")

    if st.button("Get Answer"):
        if question.strip() != "":
            answer = answer_faq(question)
            st.subheader("🧠 Answer")
            st.write(answer)
        else:
            st.warning("Please enter a question.")
