import streamlit as st
import requests
import matplotlib.pyplot as plt

# -----------------------------
# MCP SERVER CONFIGURATION
# -----------------------------
BASE_URL = "http://127.0.0.1:8000"  # Your running FastAPI server

st.set_page_config(page_title="💸 AI Expense MCP Dashboard", layout="wide")
st.title("💸 AI Expense & Budget Management MCP Server")
st.markdown("Interact with your MCP tools easily — analyze spending, predict future expenses, and get saving advice!")

# -----------------------------
# Utility Function
# -----------------------------
def call_tool(tool_name, payload={}):
    try:
        response = requests.post(f"{BASE_URL}/call_tool/{tool_name}", json=payload)
        if response.status_code == 200:
            return response.json()["result"]
        else:
            return {"error": f"Failed to call {tool_name}. Check server."}
    except Exception as e:
        return {"error": str(e)}

# -----------------------------
# Sidebar - Tool Selector
# -----------------------------
st.sidebar.header("🧰 MCP Tools")
selected_tool = st.sidebar.selectbox(
    "Select a Tool",
    [
        "get_monthly_summary",
        "get_expense_by_category",
        "get_yearly_trend",
        "predict_future_expense",
        "suggest_saving_plan",
    ],
)

# -----------------------------
# Tool 1: Monthly Summary
# -----------------------------
if selected_tool == "get_monthly_summary":
    st.subheader("📅 Monthly Summary")
    month = st.text_input("Enter Month (e.g., February):", "February")

    if st.button("Get Summary"):
        result = call_tool("get_monthly_summary", {"month": month})
        st.success(result)

# -----------------------------
# Tool 2: Expense by Category
# -----------------------------
elif selected_tool == "get_expense_by_category":
    st.subheader("📊 Expense by Category")
    month = st.text_input("Enter Month (e.g., February):", "February")

    if st.button("Show Breakdown"):
        result = call_tool("get_expense_by_category", {"month": month})
        if isinstance(result, dict) and "message" not in result:
            st.write(result)
            fig, ax = plt.subplots()
            ax.pie(result.values(), labels=result.keys(), autopct="%1.1f%%", startangle=90)
            ax.axis("equal")
            st.pyplot(fig)
        else:
            st.warning(result)

# -----------------------------
# Tool 3: Yearly Trend
# -----------------------------
elif selected_tool == "get_yearly_trend":
    st.subheader("📈 Yearly Expense Trend")
    year = st.number_input("Enter Year:", 2025)

    if st.button("Get Trend"):
        result = call_tool("get_yearly_trend", {"year": int(year)})
        if isinstance(result, dict) and "message" not in result:
            st.line_chart(result)
        else:
            st.warning(result)

# -----------------------------
# Tool 4: Predict Future Expense
# -----------------------------
elif selected_tool == "predict_future_expense":
    st.subheader("🔮 Predict Future Expense")
    if st.button("Predict"):
        result = call_tool("predict_future_expense")
        if isinstance(result, dict):
            st.success(f"Predicted next month's expense: ₹{result['predicted_expense']}")
        else:
            st.warning(result)

# -----------------------------
# Tool 5: Suggest Saving Plan
# -----------------------------
elif selected_tool == "suggest_saving_plan":
    st.subheader("💡 Suggest Saving Plan")
    income = st.number_input("Enter Monthly Income (₹):", 50000)

    if st.button("Get Suggestion"):
        result = call_tool("suggest_saving_plan", {"income": income})
        if isinstance(result, dict):
            st.write(f"**Average Monthly Expense:** ₹{result['average_monthly_expense']}")
            st.success(result["advice"])
        else:
            st.warning(result)

# -----------------------------
# Footer
# -----------------------------
st.markdown("---")
st.caption("Developed by Niraj Gunjal — Powered by FastAPI, Streamlit, and Model Context Protocol (MCP) ⚙️")
