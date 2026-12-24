import json
import re
from pathlib import Path

# Fallback dataset matching the structure of sample_faq.json
FALLBACK_DATA = {
    "greetings": ["hello", "hi", "hey", "good morning", "good afternoon"],
    "faqs": [
        {
            "question": "What are your hours of operation?",
            "answer": "We operate Monday through Friday from 9:00 AM to 6:00 PM IST."
        },
        {
            "question": "How do I submit my internship project?",
            "answer": "You can submit your public GitHub repository link through your Student Workspace."
        },
        {
            "question": "When will I receive my certificate?",
            "answer": "Certificates are reviewed and issued within 3-5 business days after your code review."
        },
        {
            "question": "What is your refund policy?",
            "answer": "We offer a 7-day return policy. Refunds are processed within 5-7 business days to your original payment method."
        },
        {
            "question": "How long does shipping take?",
            "answer": "Standard shipping takes 3-5 business days. Express shipping takes 1-2 business days."
        },
        {
            "question": "How can I contact support?",
            "answer": "You can reach our support team at administrator@datheon.in."
        }
    ]
}

# Additional keyword-to-FAQ mapping for flexible intent matching
KEYWORD_RULES = {
    "hours": "What are your hours of operation?",
    "open": "What are your hours of operation?",
    "timing": "What are your hours of operation?",
    "submit": "How do I submit my internship project?",
    "project": "How do I submit my internship project?",
    "github": "How do I submit my internship project?",
    "certificate": "When will I receive my certificate?",
    "refund": "What is your refund policy?",
    "return": "What is your refund policy?",
    "shipping": "How long does shipping take?",
    "delivery": "How long does shipping take?",
    "contact": "How can I contact support?",
    "support": "How can I contact support?",
    "email": "How can I contact support?"
}

EXIT_PATTERNS = [r"\b(bye|exit|quit|goodbye|see you)\b"]
THANKS_PATTERNS = [r"\b(thanks|thank you|appreciate)\b"]


def load_faq_data(filename: str = "sample_faq.json") -> dict:
    """Load FAQ dataset from sample_faq.json or fallback."""
    path = Path(filename)
    if path.exists():
        try:
            with open(path, "r", encoding="utf-8") as file:
                data = json.load(file)
                if "faqs" in data and isinstance(data["faqs"], list):
                    print(f"✅ Loaded FAQ dataset from '{filename}'.")
                    # Merge with fallback FAQs so both official and extra topics work
                    existing_qs = {item["question"].lower() for item in data["faqs"]}
                    for extra in FALLBACK_DATA["faqs"]:
                        if extra["question"].lower() not in existing_qs:
                            data["faqs"].append(extra)
                    return data
        except Exception as e:
            print(f"⚠️ Error loading '{filename}': {e}. Using fallback data.")
    else:
        print("⚠️ 'sample_faq.json' not found. Using built-in fallback dataset.")

    return FALLBACK_DATA


def normalize(text: str) -> str:
    """Lowercase and collapse whitespace."""
    return re.sub(r"\s+", " ", text.strip().lower())


def tokenize(text: str) -> set:
    """Extract simple alphanumeric tokens from text."""
    return set(re.findall(r"[a-z0-9]+", normalize(text)))


def find_best_faq_match(query: str, faqs: list) -> list:
    """
    Match query against FAQ list using:
    1. Keyword rules
    2. Regex / token overlap scoring
    Returns list of matched answers (supports multi-intent).
    """
    norm_query = normalize(query)
    tokens = tokenize(query)
    matched_questions = []

    # 1. Keyword rule matching (handles multi-intent by checking all keywords)
    for word, target_q in KEYWORD_RULES.items():
        if re.search(rf"\b{word}\b", norm_query):
            if target_q not in matched_questions:
                matched_questions.append(target_q)

    # 2. Token overlap / regex matching against actual FAQ questions
    if not matched_questions:
        scored = []
        for item in faqs:
            q_tokens = tokenize(item["question"])
            overlap = len(tokens & q_tokens)
            if overlap >= 2:
                scored.append((overlap, item["question"]))
        if scored:
            scored.sort(reverse=True)
            matched_questions.append(scored[0][1])

    # Map matched question names to answers
    faq_map = {item["question"]: item["answer"] for item in faqs}
    return [faq_map[q] for q in matched_questions if q in faq_map]


def build_response(user_input: str, data: dict, state: dict) -> str:
    """Generate conversational response with state management."""
    norm = normalize(user_input)
    greetings = data.get("greetings", [])

    # 1. Exit check
    for pattern in EXIT_PATTERNS:
        if re.search(pattern, norm):
            state["running"] = False
            return "Goodbye! Thanks for chatting. Have a great day! 👋"

    # 2. Thanks check
    if any(re.search(p, norm) for p in THANKS_PATTERNS):
        return "You're welcome! Let me know if you need help with anything else."

    # 3. Greeting check
    if any(re.search(rf"\b{re.escape(g)}\b", norm) for g in greetings):
        state["greeted"] = True
        return ("Hello! 👋 I'm Datheon's virtual assistant. "
                "Ask me about business hours, project submission, certificates, or support.")

    # 4. FAQ intent matching (multi-intent supported)
    answers = find_best_faq_match(user_input, data.get("faqs", []))
    if answers:
        return "\n".join(answers)

    # 5. Graceful fallback
    return ("🤔 I'm not sure I understood that. You can ask about:\n"
            "• Business hours\n"
            "• Project submission\n"
            "• Certificate issuance\n"
            "• Refund / shipping policy\n"
            "• Contact support\n"
            "Type 'bye', 'exit', or 'quit' to end the chat.")


def run_chatbot():
    data = load_faq_data()
    state = {"running": True, "greeted": False}

    print("=" * 55)
    print("   DATHEON RULE-BASED TERMINAL ASSISTANT")
    print("   Type 'bye', 'exit', or 'quit' to end the chat.")
    print("=" * 55)

    while state["running"]:
        try:
            user_input = input("\nYou: ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\nBot: Session interrupted. Goodbye!")
            break

        if not user_input:
            print("Bot: Please type a message.")
            continue

        reply = build_response(user_input, data, state)
        print(f"Bot: {reply}")

    print("=" * 55)
    print("   SESSION ENDED")


if __name__ == "__main__":
    run_chatbot()