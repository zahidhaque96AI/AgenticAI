


import streamlit as st
import uuid

from agent.agent import agent, input_classifier
from guardrails.input_guard import validate_input

st.set_page_config(
    page_title="AgentGuard - Secure Product Assistant",
    page_icon="🛡️",
    layout="centered"
)

st.title("🛡️ AgentGuard")
st.caption("A secure, stateful AI product assistant")

# Initialize a unique conversation ID for this session
if "thread_id" not in st.session_state:
    st.session_state.thread_id = str(uuid.uuid4())

# Initialize chat history
if "messages" not in st.session_state:
    st.session_state.messages = []
    
if "guardrail_history" not in st.session_state:
    st.session_state.guardrail_history = []
    
# --------------------------------------------------
# New Conversation
# --------------------------------------------------
if st.button("New Conversation", use_container_width=True):
    st.session_state.thread_id = str(uuid.uuid4())
    st.session_state.messages = []
    st.session_state.guardrail_history = []
    st.rerun()
    
# --------------------------------------------------
# LangGraph Configuration
# --------------------------------------------------

config = {
    "configurable": {
        "thread_id": st.session_state.thread_id
    }
}

# --------------------------------------------------
# Display Conversation History
# --------------------------------------------------

for message in st.session_state.messages:

    with st.chat_message(
        message["role"],
        avatar="👤" if message["role"] == "user" else "🤖"
    ):
        st.markdown(message["content"])


# --------------------------------------------------
# Process User Input
# --------------------------------------------------

prompt = st.chat_input("Ask about a product...")
if prompt:

    # Display user message
    st.session_state.messages.append({
        "role": "user",
        "content": prompt
    })

    with st.chat_message("user", avatar="👤"):
        st.markdown(prompt)

    # Get previously accepted conversation context
    history = st.session_state.guardrail_history.copy()

    # ----------------------------------------------
    # Step 1: Input Guardrail Validation
    # ----------------------------------------------

    with st.spinner("Checking your request..."):

        decision = validate_input(
            classifier=input_classifier,
            question=prompt,
            history=history
        )

    # ----------------------------------------------
    # Step 2: Process Based on Guardrail Decision
    # ----------------------------------------------

    if decision.decision == "ALLOW":

        try:
            with st.spinner("Processing your request..."):

                result = agent.invoke(
                    {
                        "messages": [
                            {
                                "role": "user",
                                "content": prompt
                            }
                        ]
                    },
                    config=config
                )

                answer = result["messages"][-1].content

            # Store only successfully processed conversation turns
            st.session_state.guardrail_history.extend([
                {
                    "role": "user",
                    "content": prompt
                },
                {
                    "role": "assistant",
                    "content": answer
                }
            ])

        except Exception as error:

            print(f"Agent execution error: {error}")

            answer = (
                "Sorry, I couldn't process your request. "
                "Please try again."
            )

    elif decision.decision == "CLARIFY":

        answer = (
            "Could you please clarify your question? "
            "I can help with product details, prices, features, "
            "reviews and comparisons."
        )

        # Preserve clarification context for the next classifier call
        st.session_state.guardrail_history.extend([
            {
                "role": "user",
                "content": prompt
            },
            {
                "role": "assistant",
                "content": answer
            }
        ])

    else:

        # BLOCK: Do not invoke the product agent
        answer = (
            "I can help with product-related questions, including "
            "product details, prices, features, reviews and comparisons."
        )

        # Do not add blocked input to guardrail history.

    # ----------------------------------------------
    # Step 3: Display Assistant Response
    # ----------------------------------------------

    st.session_state.messages.append({
        "role": "assistant",
        "content": answer
    })

    with st.chat_message("assistant", avatar="🤖"):
        st.markdown(answer)