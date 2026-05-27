# Hệ thống Quản lý Nhân sự - Rikkei Education

try:
    num_employees = int(input("Nhập số lượng nhân viên: "))
except ValueError:
    print("Số lượng nhân viên phải là số nguyên.")
    exit()

for i in range(1, num_employees + 1):
    print(f"\n--- Nhân viên {i} ---")
    name = input("Nhập tên nhân viên: ")
    try:
        work_days = int(input("Nhập số ngày làm: "))
    except ValueError:
        print("Dữ liệu không hợp lệ")
        continue

    # 4.3 Kiểm tra dữ liệu hợp lệ (0 -> 22)
    if work_days < 0 or work_days > 22:
        print("Dữ liệu không hợp lệ")
        continue
    
    # 4.4 Kiểm tra nghỉ toàn bộ
    if work_days == 0:
        print(f"{name}: Nhân viên nghỉ toàn bộ tháng")
        continue
    
    # 4.5 Hiển thị biểu đồ bằng nested loop
    # Yêu cầu bắt buộc sử dụng vòng lặp lồng nhau
    print(f"{name}: ", end="")
    for row in range(1): # Chỉ cần 1 hàng ngang
        for col in range(work_days):
            print("*", end="")
    print() # Xuống dòng sau khi in xong biểu đồ

    # 4.6 Thống kê mức độ làm việc
    if work_days >= 18:
        print("Làm việc chăm chỉ")
    elif work_days < 10:
        print("Làm việc ít")
    else:
        print("Làm việc bình thường")