# --- Day 3: Double-Entry Bookkeeping Validation ---
def validate_entry(debit_amount, credit_amount):
    return debit_amount == credit_amount

# Bút toán 1: Rút tiền gửi ngân hàng nhập quỹ tiền mặt (10 triệu)
debit_111 = 10000000   # Nợ TK 111 (Tiền mặt)
credit_112 = 10000000  # Có TK 112 (Tiền gửi ngân hàng)

print("=== KIỂM TRA BÚT TOÁN ĐƠN ===")
print(f"Nợ TK 111: {debit_111:,.0f} VND | Có TK 112: {credit_112:,.0f} VND")
print(f"Trạng thái Cân bằng: {validate_entry(debit_111, credit_112)}")
