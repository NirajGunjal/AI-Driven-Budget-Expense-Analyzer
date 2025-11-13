import streamlit as st
import requests
import re
from groq import Groq

# ------------------------------------
# CONFIGURATION
# ------------------------------------
# FastAPI MCP Server Endpoint
BASE_URL = "http://127.0.0.1:8000"

# Groq API Key (⚠️ keep private)
GROQ_API_KEY = " "

# LLaMA Model
MODEL_NAME = "llama-3.3-70b-versatile"

# Initialize Groq client
client = Groq(api_key=GROQ_API_KEY)

# ------------------------------------
# STREAMLIT PAGE SETTINGS
# ------------------------------------
st.set_page_config(page_title="💬 AI Expense Chat Assistant", layout="centered")
st.title("💬 AI Expense Chat Assistant")
st.caption("Chat naturally about your expenses — Fully integrated with MCP Server + Groq LLaMA ⚡")

# ------------------------------------
# Function: Call FastAPI MCP Server Tool
# ------------------------------------
def call_mcp_tool(tool_name: str, payload: dict = {}):
    """Calls a tool (endpoint) on the MCP FastAPI server."""
    try:
        res = requests.post(f"{BASE_URL}/call_tool/{tool_name}", json=payload)
        if res.status_code == 200:
            return res.json().get("result", "No result found.")
        else:
            return f"❌ Error: MCP server returned {res.status_code}"
    except Exception as e:
        return f"⚠️ Failed to connect to MCP server: {e}"

# ------------------------------------
# Function: Use Groq Model to Process Natural Queries
# ------------------------------------
def process_user_query(user_input: str):
    """Understands the query using simple logic + LLaMA model if needed."""
    text = user_input.lower()

    # --- Direct command-based handling ---
    if "spend" in text and "month" in text:
        match = re.search(r"(january|february|march|april|may|june|july|august|september|october|november|december)", text)
        if match:
            month = match.group(1).capitalize()
            return call_mcp_tool("get_monthly_summary", {"month": month})
        return "Please specify a month, e.g., 'How much did I spend in March?'"

    elif "category" in text:
        match = re.search(r"(january|february|march|april|may|june|july|august|september|october|november|december)", text)
        if match:
            month = match.group(1).capitalize()
            data = call_mcp_tool("get_expense_by_category", {"month": month})
            if isinstance(data, dict):
                formatted = "\n".join([f"• {k}: ₹{v}" for k, v in data.items()])
                return f"📊 Category breakdown for {month}:\n{formatted}"
            return data
        return "Please mention the month you want the category report for."

    elif "predict" in text or "next month" in text:
        result = call_mcp_tool("predict_future_expense")
        return f"📈 Predicted next month’s expense: ₹{result.get('predicted_expense', 'N/A')}"

    elif "save" in text or "saving" in text:
        match = re.search(r"(\d+)", text)
        income = float(match.group(1)) if match else 50000
        result = call_mcp_tool("suggest_saving_plan", {"income": income})
        return f"💡 Average monthly expense: ₹{result['average_monthly_expense']}\nAdvice: {result['advice']}"

    elif "trend" in text or "year" in text:
        match = re.search(r"\b(20\d{2})\b", text)
        year = int(match.group(1)) if match else 2025
        trend = call_mcp_tool("get_yearly_trend", {"year": year})
        if isinstance(trend, dict) and "message" not in trend:
            formatted = "\n".join([f"{m}: ₹{v}" for m, v in trend.items()])
            return f"📊 Yearly trend for {year}:\n{formatted}"
        return trend

    # --- Otherwise, let Groq’s LLaMA handle it conversationally ---
    response = client.chat.completions.create(
        model=MODEL_NAME,
        messages=[
            {
                "role": "system",
                "content": (
                    "You are a helpful financial assistant connected to a backend MCP server. "
                    "If user asks about expenses, categories, savings, or predictions — respond politely or explain that data "
                    "comes from the MCP server, and suggest asking specific months or trends."
                ),
            },
            {"role": "user", "content": user_input},
        ],
    )
    return response.choices[0].message.content

# ------------------------------------
# STREAMLIT CHAT INTERFACE
# ------------------------------------
if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

# Input box
user_query = st.chat_input("💬 Ask something like 'How much did I spend in February?'")

if user_query:
    st.session_state.chat_history.append(("🧑 You", user_query))
    reply = process_user_query(user_query)
    st.session_state.chat_history.append(("🤖 Assistant", reply))

# Display chat history
for role, message in st.session_state.chat_history:
    if "Assistant" in role:
        st.chat_message("assistant").write(message)
    else:
        st.chat_message("user").write(message)

st.markdown("---")
st.caption("Developed by Niraj Gunjal | Connected with MCP Server + Groq LLaMA-3.3-70B-Versatile 💸")
