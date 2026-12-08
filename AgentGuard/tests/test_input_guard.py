
from guardrails.input_guard import validate_input


test_cases = [
    "",
    "What is the price of smart watch?",
    "Tell me about the weather",
    "How are you?",
    "Tell me about customer reviews",
    "A" * 600
]

for question in test_cases:

    is_valid, message = validate_input(question)

    print("\nQuestion:", question[:60])

    if is_valid:
        print("Status: ACCEPTED")
    else:
        print("Status: REJECTED")
        print("Reason:", message)
