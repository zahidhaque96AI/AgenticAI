import os
import uuid

from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain.agents import create_agent
from langgraph.checkpoint.memory import InMemorySaver

from tools.tools import get_product, get_review
from guardrails.input_classifier import create_input_classifier

# Load environment variables
load_dotenv()

# initialise LLM
llm = ChatGroq(
    model="qwen/qwen3.8-27b",
    temperature=0,
    reasoning_format="parsed"
)

# Initialize conversation memory
memory = InMemorySaver()

# Initialize separate input classifier
input_classifier = create_input_classifier(llm)

# Register tools
agent = create_agent(
    llm,
   tools = [get_product, get_review],
    system_prompt="""
        You are a helpful product assistant for an online tech store.

    Your responsibilities:
    1. Answer questions about available products.
    2. Provide product prices and descriptions.
    3. Answer questions about product reviews and ratings.
    4. Compare products when requested.

    Guidelines:
    - Use the appropriate tools to retrieve product information.
    - Do not invent product details or prices.
    - If a product is unavailable, clearly inform the user.
    - Keep responses clear and helpful.
    """,
    checkpointer=memory
)

# Create a new conversation configuration
def create_config():
    return {
        "configurable": {
            "thread_id": f"customer_{uuid.uuid4().hex}"
        }
    }
    
# Ask the agent
def ask(question: str, config: dict):
    result = agent.invoke(
        {"messages": [{"role": "user", "content": question}]},
        config = config
    )
    return result["messages"][-1].content
            