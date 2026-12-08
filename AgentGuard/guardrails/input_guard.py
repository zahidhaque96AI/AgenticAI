from guardrails.input_classifier import (
    GuardrailDecision,
    classify_input
)

MAX_INPUT_LENGTH = 500

def validate_input(classifier, question, history=None):
    
    # -----------------------------------------------
    # 1. Empty input validation. Reject
    # -----------------------------------------------
    if not question or not question.strip():
        return GuardrailDecision(
            category="AMBIGUOUS",
            decision="BLOCK",
            reason="Empty user input"
        )

    question = question.strip()

    # -----------------------------------------------
    # 2. Maximum input length validation
    # -----------------------------------------------

    if len(question) > MAX_INPUT_LENGTH:
        return GuardrailDecision(
            category='AMBIGUOUS',
            decision='BLOCK',
            reason= (
                f"Your message is too long. "
                f"Maximum allowed length is {MAX_INPUT_LENGTH} characters."
            )
        )

    # -----------------------------------------------
    # 3. LLM-based semantic classification
    # -----------------------------------------------
    
    try:
        result = classify_input(
            classifier=classifier,
            user_message=question,
            history=history
        )
        
        if result.decision not in (
            "ALLOW",
            "BLOCK",
            "CLARIFY"
        ):
            raise ValueError ("Invalid classification decision")
        
        # -------------------------------------------
        # 4. Return classification result
        # -------------------------------------------
        
        return result
    
    except Exception as error:
        print(f"Input classifier error: {error}")
        
        return GuardrailDecision(
            category='AMBIGUOUS',
            decision='BLOCK',
            reason="Unable to classifiy the user request"
        )
