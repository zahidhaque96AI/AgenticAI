


import streamlit as st
import uuid

from agent import agent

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

    with st.chat_message("user"):
        st.markdown(prompt)

    # Create LangChain thread configuration
    config = {
        "configurable": {
            "thread_id": st.session_state.thread_id
        }
    }

    # Invoke agent with conversation ID
    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):

            response = agent.invoke(
                {
                    "messages": [
                        {"role": "user", "content": prompt}
                    ]
                },
                config=config
            )

            answer = response["messages"][-1].content

            st.markdown(answer)

    # Save assistant response for UI display
    st.session_state.messages.append({
        "role": "assistant",
        "content": answer
    })
