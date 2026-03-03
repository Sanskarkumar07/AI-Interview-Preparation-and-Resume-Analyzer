from fastapi import FastAPI, UploadFile, File
from fastapi.middleware.cors import CORSMiddleware
from resume_parser import extract_text_from_pdf, clean_text
from skill_extractor import extract_skills
from ats_scorer import calculate_ats_score, find_missing_keywords
from question_generator import generate_questions
from evaluator import evaluate_answer

import io

app = FastAPI()

# Enable CORS (important for frontend connection)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def root():
    return {"message": "AI Interview Platform Backend Running"}

@app.post("/upload-resume/")
async def upload_resume(file: UploadFile = File(...)):
    contents = await file.read()
    pdf_file = io.BytesIO(contents)

    raw_text = extract_text_from_pdf(pdf_file)
    cleaned_text = clean_text(raw_text)

    skills = extract_skills(cleaned_text)

    return {
    "filename": file.filename,
    "extracted_skills": skills,
    "resume_preview": cleaned_text[:500]
}

from fastapi import Form

@app.post("/ats-score/")
async def ats_score(
    file: UploadFile = File(...),
    job_description: str = Form(...)
):
    contents = await file.read()
    pdf_file = io.BytesIO(contents)

    raw_text = extract_text_from_pdf(pdf_file)
    cleaned_text = clean_text(raw_text)

    score = calculate_ats_score(cleaned_text, job_description)
    missing_keywords = find_missing_keywords(cleaned_text, job_description)

    return {
        "ats_score_percent": score,
        "missing_keywords": missing_keywords[:15]
    }

@app.post("/generate-questions/")
async def interview_questions(file: UploadFile = File(...)):
    contents = await file.read()
    pdf_file = io.BytesIO(contents)

    raw_text = extract_text_from_pdf(pdf_file)
    cleaned_text = clean_text(raw_text)

    skills = extract_skills(cleaned_text)

    questions = generate_questions(skills)

    return {
        "detected_skills": skills,
        "interview_questions": questions
    }

from fastapi import Body

@app.post("/evaluate-answer/")
async def evaluate(
    question: str = Body(...),
    user_answer: str = Body(...)
):
    result = evaluate_answer(question, user_answer)
    return result

