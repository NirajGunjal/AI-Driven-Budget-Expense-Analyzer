from fastapi import FastAPI
from models import ToolInfo, DiscoveryResponse
from tools.time_tool import (
    get_monthly_summary,
    get_expense_by_category,
    get_yearly_trend,
    predict_future_expense,
    suggest_saving_plan,
)

app = FastAPI(title="💸 AI Expense & Budget MCP Server", version="2.0")

TOOLS = {
    "get_monthly_summary": {
        "function": lambda req: get_monthly_summary(req.get("month", "")),
        "description": "Shows total spending and top category for a given month.",
        "input_schema": {"month": "string"},
        "output_schema": {"summary": "string"},
    },
    "get_expense_by_category": {
        "function": lambda req: get_expense_by_category(req.get("month", "")),
        "description": "Breaks down expenses by category for a given month.",
        "input_schema": {"month": "string"},
        "output_schema": {"category_expenses": "dict"},
    },
    "get_yearly_trend": {
        "function": lambda req: get_yearly_trend(int(req.get("year", 2025))),
        "description": "Returns month-wise total expenses for a given year.",
        "input_schema": {"year": "int"},
        "output_schema": {"trend": "dict"},
    },
    "predict_future_expense": {
        "function": lambda req: predict_future_expense(),
        "description": "Predicts the next month's expense using Linear Regression.",
        "input_schema": {},
        "output_schema": {"predicted_expense": "float"},
    },
    "suggest_saving_plan": {
        "function": lambda req: suggest_saving_plan(float(req.get("income", 50000))),
        "description": "Suggests how much to save based on your income.",
        "input_schema": {"income": "float"},
        "output_schema": {"advice": "string"},
    },
}

@app.get("/discover", response_model=DiscoveryResponse)
def discover_tools():
    tool_list = [
        ToolInfo(
            name=name,
            description=data["description"],
            input_schema=data["input_schema"],
            output_schema=data["output_schema"],
        )
        for name, data in TOOLS.items()
    ]
    return DiscoveryResponse(tools=tool_list)

@app.post("/call_tool/{tool_name}")
def call_tool(tool_name: str, request: dict = {}):
    if tool_name not in TOOLS:
        return {"error": f"Tool '{tool_name}' not found"}
    tool_func = TOOLS[tool_name]["function"]
    result = tool_func(request)
    return {"tool": tool_name, "result": result}

@app.get("/")
def root():
    return {"message": "✅ AI Expense & Budget MCP Server is running!", "tools": list(TOOLS.keys())}
