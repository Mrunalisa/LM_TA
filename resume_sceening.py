
import re
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
def clean_text(text):
    text = text.lower()
    text = re.sub(r'[^a-zA-Z ]', ' ', text)
    return text
def compute_similarity(resume_text, job_text):
    cv = TfidfVectorizer(stop_words='english')
    vectors = cv.fit_transform([resume_text, job_text])
    similarity = cosine_similarity(vectors[0:1], vectors[1:2])[0][0]
    return similarity
def screen_resume(resume_file, job_file):
    resume = open(resume_file, "r").read()
    job = open(job_file, "r").read()
    resume_clean = clean_text(resume)
    job_clean = clean_text(job)
    score = compute_similarity(resume_clean, job_clean)
    if score > 0.7:
        decision = "Highly suitable"
    elif score > 0.4:
        decision = "Moderately suitable"
    else:
        decision = "Not suitable"
    return {
        "score": round(score * 100, 2),
        "decision": decision
    }
