


import streamlit as st
import uuid

from agent.agent import agent
from guardrails.input_guard import validate_input

st.set_page_config(
    page_title="Product Assistant",
    page_icon="🛍️"
)

st.title("🛍️ Product Assistant")

# Initialize a unique conversation ID for this session
if "thread_id" not in st.session_state:
    st.session_state.thread_id = str(uuid.uuid4())

# Initialize chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Display conversation ID
st.caption(f"Conversation ID: {st.session_state.thread_id}")

# New conversation button
if st.button("➕ New Conversation"):
    st.session_state.thread_id = str(uuid.uuid4())
    st.session_state.messages = []
    st.rerun()

# Display previous messages
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# Get user input
if prompt := st.chat_input("Ask about a product..."):

    # Display user message
    st.session_state.messages.append({
        "role": "user",
        "content": prompt
    })
    
    # Create LangChain thread configuration
    config = {
        "configurable": {
            "thread_id": st.session_state.thread_id
        }
    }
    
    # ------------------------------
    # Input Guardrail
    # ------------------------------
    is_valid, error_message = validate_input(prompt)
    
    if not is_valid:
        # Reject the request
        answer = error_message
        
    else:
        try:
            # Invoke agent with conversation ID
            result = agent.invoke(
                {
                    "messages": [
                        {"role": "user", "content": prompt}
                    ]
                },
                config=config
            )
            answer = result["messages"][-1].content
            
        except Exception as e:
            response = "Sorry, something went wrong while processing your request."
            print(f"Agent error: {e}")
            
    # --------------------------------
    # 7. Display assistant response
    # --------------------------------
    st.markdown(answer)

    # Save assistant response for UI display
    st.session_state.messages.append({
        "role": "assistant",
        "content": answer
    })
