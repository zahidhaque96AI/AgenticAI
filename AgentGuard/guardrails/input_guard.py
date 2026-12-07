
MAX_INPUT_LENGTH = 500

ALLOWED_KEYWORDS = [
    "product",
    "price",
    "cost",
    "watch",
    "headphone",
    "keyboard",
    "stand",
    "review",
    "rating",
    "customer",
    "description",
    "battery",
    "features",
    "buy",
    "compare"
]


def validate_input(question: str):

    # 1. Check empty input
    if not question or not question.strip():
        return False, "Please enter a question."

    question = question.strip()

    # 2. Check maximum input length
    if len(question) > MAX_INPUT_LENGTH:
        return False, (
            f"Your message is too long. "
            f"Maximum allowed length is {MAX_INPUT_LENGTH} characters."
        )

    # 3. Check whether the question is product-related
    question_lower = question.lower()

    if not any(keyword in question_lower for keyword in ALLOWED_KEYWORDS):
        return False, (
            "I can help only with product-related questions, "
            "such as prices, descriptions and customer reviews."
        )

    return True, None
