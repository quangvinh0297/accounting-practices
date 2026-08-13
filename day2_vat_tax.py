# --- Day 2: Value Added Tax (VAT) Calculator ---
gross_sales = 200000000  # Doanh thu chưa thuế: 200 triệu
vat_rate = 0.10          # Thuế suất GTGT: 10%

output_vat = gross_sales * vat_rate
total_with_vat = gross_sales + output_vat

print("=== BÁO CÁO THUẾ GTGT ĐẦU RA ===")
print(f"Doanh thu tính thuế: {gross_sales:,.0f} VND")
print(f"Thuế GTGT đầu ra (10%): {output_vat:,.0f} VND")
print(f"Tổng thanh toán:      {total_with_vat:,.0f} VND")
