
import re
from difflib import SequenceMatcher

INTENTS = {
    "courses": ["course", "courses", "programme", "programmes", "degree", "department"],
    "admission": ["admission", "admissions", "apply", "application", "join", "enroll"],
    "fees": ["fee", "fees", "payment", "tuition", "cost", "structure"],
    "scholarship": ["scholarship", "scholarships", "financial aid"],
    "hostel": ["hostel", "accommodation", "room", "stay"],
    "placements": ["placement", "placements", "job", "jobs", "career", "recruitment"]
}

def normalize(text):
    text = text.lower()
    text = re.sub(r"[^a-z0-9\s]", " ", text)
    return " ".join(text.split())

def get_intent(text):
    words = normalize(text).split()

    for intent, keywords in INTENTS.items():
        if any(keyword in words for keyword in keywords):
            return intent

    return None

def similarity(a, b):
    words_a = set(normalize(a).split())
    words_b = set(normalize(b).split())

    if not words_a or not words_b:
        return 0

    overlap = len(words_a & words_b) / len(words_a | words_b)
    sequence_score = SequenceMatcher(
        None, normalize(a), normalize(b)
    ).ratio()

    return (overlap * 0.7) + (sequence_score * 0.3)

def get_answer(user_question, faqs):
    if not faqs:
        return "College information is not available yet. Please contact the college office."

    user_intent = get_intent(user_question)

    if user_intent:
        matching_faqs = [
            faq for faq in faqs
            if get_intent(faq["question"]) == user_intent
        ]

        if matching_faqs:
            best = max(
                matching_faqs,
                key=lambda item: similarity(
                    user_question, item["question"]
                )
            )
            return best["answer"]

    best = max(
        faqs,
        key=lambda item: similarity(
            user_question, item["question"]
        )
    )

    if similarity(user_question, best["question"]) >= 0.35:
        return best["answer"]

    return (
        "Sorry, I couldn't understand that question. "
        "Please ask about courses, admissions, fees, "
        "scholarships, hostel or placements."
    )
