# --- Day 3: Double-Entry Bookkeeping Validation ---
def validate_entry(debit_amount, credit_amount):
    return debit_amount == credit_amount

# Bút toán 1: Rút tiền gửi ngân hàng nhập quỹ tiền mặt (10 triệu)
debit_111 = 10000000   # Nợ TK 111 (Tiền mặt)
credit_112 = 10000000  # Có TK 112 (Tiền gửi ngân hàng)

print("=== KIỂM TRA BÚT TOÁN ĐƠN ===")
print(f"Nợ TK 111: {debit_111:,.0f} VND | Có TK 112: {credit_112:,.0f} VND")
print(f"Trạng thái Cân bằng: {validate_entry(debit_111, credit_112)}")

# --- Part 2: General Journal Ledger Verification ---
journal_entries = [
    {"ref": "PKT01", "debit": 10000000, "credit": 10000000, "desc": "Rút TGNH nhập quỹ tiền mặt"},
    {"ref": "PKT02", "debit": 25000000, "credit": 25000000, "desc": "Mua hàng hóa thanh toán ngay"},
    {"ref": "PKT03", "debit": 15000000, "credit": 15000000, "desc": "Trả tiền nhà cung cấp"}
]

total_debit = sum(entry["debit"] for entry in journal_entries)
total_credit = sum(entry["credit"] for entry in journal_entries)

print("\n=== TỔNG HỢP SỔ NHẬT KÝ CHUNG ===")
for entry in journal_entries:
    print(f"[{entry['ref']}] {entry['desc']}: {entry['debit']:,.0f} VND")

print("-" * 45)
print(f"Tổng Nợ (Total Debit):   {total_debit:,.0f} VND")
print(f"Tổng Có (Total Credit):  {total_credit:,.0f} VND")
print(f"Hợp lệ (Tổng Nợ = Tổng Có): {total_debit == total_credit}")
