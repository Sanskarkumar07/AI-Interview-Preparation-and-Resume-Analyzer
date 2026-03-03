import spacy

# Load spaCy model
nlp = spacy.load("en_core_web_sm")

# Custom technical skills list (expand later)
SKILL_KEYWORDS = [
    "python", "java", "c++", "machine learning",
    "deep learning", "tensorflow", "pytorch",
    "nlp", "computer vision", "data science",
    "sql", "mongodb", "react", "fastapi",
    "flask", "docker", "aws", "git",
    "html", "css", "javascript"
]

def extract_skills(text):
    doc = nlp(text.lower())
    extracted_skills = set()

    for token in doc:
        if token.text in SKILL_KEYWORDS:
            extracted_skills.add(token.text)

    # Phrase matching for multi-word skills
    for skill in SKILL_KEYWORDS:
        if skill in text.lower():
            extracted_skills.add(skill)

    return list(extracted_skills)