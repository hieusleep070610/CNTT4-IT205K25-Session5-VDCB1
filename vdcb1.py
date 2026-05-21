# Do vòng ngoài là month , trong là branch nên kết quả mới ra
# Chi nhánh 1 - Tháng 1, Chi nhánh 2 - Tháng 1, Chi nhánh 3 - Tháng 1.

#Sửa
branch_count = int(input("Nhập số lượng chi nhánh: "))
month_count = 3

for branch in range(1, branch_count + 1):
    for month in range(1, month_count + 1):
        revenue = int(
            input(f"Nhập doanh thu Chi nhánh {branch}, tháng {month}: ")
        )

for branch in range(1, branch_count + 1):
    for month in range(1, month_count + 1):
        print(f"Chi nhánh {branch}, tháng {month}: {revenue} triệu đồng")