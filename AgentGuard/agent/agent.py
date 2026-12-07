import os
import uuid

from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain.agents import create_agent
from langgraph.checkpoint.memory import InMemorySaver

from tools.tools import get_product, get_review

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

# Register tools
tools = [get_product, get_review]

agent = create_agent(
    llm,
    tools= tools,
    system_prompt="""
        You are a helpful product assistant for an online tech store.
            1. Use get_product for product price and description.
            2. Use get_review for customer review count and rating.
            3. If the user asks for both, call both tools.
            4. Never assume product information.
            Always use the information returned by the tools.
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
            