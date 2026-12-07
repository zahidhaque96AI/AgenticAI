import streamlit as st
from agent import ask, create_config 

if "config" not in st.session_state:
    st.session_state.config = create_config()
  
question = st.chat_input("Ask about a product")

if question:
    response = ask(question, st.session_state.config )
    st.write(response)