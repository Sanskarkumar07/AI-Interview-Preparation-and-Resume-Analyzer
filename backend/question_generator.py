import random

TECH_QUESTION_BANK = {
    "python": [
        "Explain the difference between list and tuple in Python.",
        "What are decorators in Python?",
        "How does memory management work in Python?"
    ],
    "machine learning": [
        "Explain bias-variance tradeoff.",
        "What is overfitting and how do you prevent it?",
        "Difference between supervised and unsupervised learning?"
    ],
    "sql": [
        "What is the difference between INNER JOIN and LEFT JOIN?",
        "Explain normalization in databases.",
        "How do indexes improve performance?"
    ],
    "docker": [
        "What is Docker and how does it work?",
        "Difference between Docker image and container?"
    ],
    "aws": [
        "What is EC2?",
        "Difference between S3 and EBS?"
    ]
}

HR_QUESTIONS = [
    "Tell me about yourself.",
    "Describe a challenging project you worked on.",
    "Why should we hire you?",
    "What are your strengths and weaknesses?"
]

BEHAVIORAL_QUESTIONS = [
    "Describe a time you handled a conflict in a team.",
    "Tell me about a failure and what you learned.",
    "How do you handle deadlines?"
]


def generate_questions(skills):
    technical_questions = []

    for skill in skills:
        if skill in TECH_QUESTION_BANK:
            technical_questions.extend(TECH_QUESTION_BANK[skill])

    # Random selection
    technical_questions = random.sample(
        technical_questions,
        min(5, len(technical_questions))
    )

    return {
        "technical_questions": technical_questions,
        "hr_questions": random.sample(HR_QUESTIONS, 2),
        "behavioral_questions": random.sample(BEHAVIORAL_QUESTIONS, 2)
    }