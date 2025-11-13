import requests

BASE_URL = "http://127.0.0.1:8000"

print("\n🔹 Server Status:")
print(requests.get(f"{BASE_URL}/").json())

print("\n🔹 Tools:")
print(requests.get(f"{BASE_URL}/discover").json())

print("\n🔹 Monthly Summary (February):")
print(requests.post(f"{BASE_URL}/call_tool/get_monthly_summary", json={"month": "February"}).json())

print("\n🔹 Expense by Category (February):")
print(requests.post(f"{BASE_URL}/call_tool/get_expense_by_category", json={"month": "February"}).json())

print("\n🔹 Yearly Trend (2025):")
print(requests.post(f"{BASE_URL}/call_tool/get_yearly_trend", json={"year": 2025}).json())

print("\n🔹 Predict Future Expense:")
print(requests.post(f"{BASE_URL}/call_tool/predict_future_expense", json={}).json())

print("\n🔹 Suggest Saving Plan (income = ₹50,000):")
print(requests.post(f"{BASE_URL}/call_tool/suggest_saving_plan", json={"income": 50000}).json())
