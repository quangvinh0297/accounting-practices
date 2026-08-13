# --- Day 2: Value Added Tax (VAT) Calculator ---
gross_sales = 200000000  # Doanh thu chưa thuế: 200 triệu
vat_rate = 0.10          # Thuế suất GTGT: 10%

output_vat = gross_sales * vat_rate
total_with_vat = gross_sales + output_vat

print("=== BÁO CÁO THUẾ GTGT ĐẦU RA ===")
print(f"Doanh thu tính thuế: {gross_sales:,.0f} VND")
print(f"Thuế GTGT đầu ra (10%): {output_vat:,.0f} VND")
print(f"Tổng thanh toán:      {total_with_vat:,.0f} VND")

# --- Part 2: Deductible VAT & Corporate Income Tax (CIT) ---
input_vat = 12000000      # Thuế GTGT đầu vào được khấu trừ: 12 triệu
net_vat_payable = max(0, output_vat - input_vat)

cit_rate = 0.20           # Thuế suất TNDN: 20%
taxable_profit = 50000000 # Lợi nhuận chịu thuế: 50 triệu
cit_payable = taxable_profit * cit_rate

print("\n=== NGHĨA VỤ THUẾ PHẢI NỘP ===")
print(f"Thuế GTGT phải nộp:  {net_vat_payable:,.0f} VND")
print(f"Thuế TNDN tạm nộp:   {cit_payable:,.0f} VND")
