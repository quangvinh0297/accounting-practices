# --- Day 1: Revenue & Expense Tracker ---
revenue = 150000000  # Doanh thu: 150 triệu
expenses = 90000000  # Chi phí: 90 triệu

print("=== BÁO CÁO THU CHI CƠ BẢN ===")
print(f"Tổng doanh thu: {revenue:,.0f} VND")
print(f"Tổng chi phí:   {expenses:,.0f} VND")

# --- Part 2: Profit & Profit Margin ---
net_profit = revenue - expenses
profit_margin = (net_profit / revenue) * 100

print(f"Lợi nhuận ròng: {net_profit:,.0f} VND")
print(f"Biên lợi nhuận: {profit_margin:.2f}%")
