from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# Simple model answers (expand later)
MODEL_ANSWERS = {
    "Explain bias-variance tradeoff.": 
        "Bias is error due to overly simplistic assumptions. Variance is error due to model sensitivity to small fluctuations in training data. The tradeoff balances underfitting and overfitting.",
    
    "What are decorators in Python?":
        "Decorators are functions that modify the behavior of another function without changing its source code. They use the @ syntax."
}

def evaluate_answer(question, user_answer):
    if question not in MODEL_ANSWERS:
        return {
            "score": 50,
            "feedback": "Basic answer provided. Try adding more technical depth."
        }

    model_answer = MODEL_ANSWERS[question]

    documents = [model_answer, user_answer]

    tfidf = TfidfVectorizer(stop_words="english")
    tfidf_matrix = tfidf.fit_transform(documents)

    similarity = cosine_similarity(tfidf_matrix[0:1], tfidf_matrix[1:2])[0][0]
    score = round(similarity * 100, 2)

    if score > 75:
        feedback = "Excellent answer. Strong technical understanding."
    elif score > 50:
        feedback = "Good answer but can include more technical details."
    else:
        feedback = "Answer lacks depth. Try explaining concepts with examples."

    return {
        "score": score,
        "feedback": feedback
    }