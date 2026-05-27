# (1) Phân tích và thiết kế giải pháp
# Phân tích Input/Output
# Input:

# Số lượng chi nhánh (Số nguyên dương).

# Số học viên đi học của từng lớp (Số nguyên).

# Output:

# Trạng thái của từng lớp: "Lớp học ổn định", "Lớp cần được nhắc nhở theo dõi", hoặc thông báo bỏ qua (vắng toàn bộ).

# Thông báo lỗi khi dữ liệu không hợp lệ.

# Đề xuất giải pháp
# Sử dụng vòng lặp lồng nhau:

# Vòng lặp ngoài (chi nhánh): Duyệt qua tổng số chi nhánh.

# Vòng lặp trong (lớp học): Duyệt qua 2 lớp của mỗi chi nhánh.

# Sử dụng vòng lặp while True bên trong vòng lặp lớp để đảm bảo nếu người dùng nhập số âm, hệ thống bắt buộc phải nhập lại (xử lý Bẫy 1).

# Sử dụng câu lệnh điều kiện (if-elif-else) để đánh giá trạng thái lớp học dựa trên số học viên (xử lý Bẫy 2).

# Thiết kế thuật toán (Pseudocode)
# Nhập so_luong_chi_nhanh.

# Vòng lặp i từ 1 đến so_luong_chi_nhanh:
# a. In tên chi nhánh.
# b. Vòng lặp j từ 1 đến 2 (lớp):
# i. Dùng while True để nhập so_hoc_vien.
# ii. Nếu so_hoc_vien < 0: in thông báo lỗi, tiếp tục vòng lặp while.
# iii. Nếu so_hoc_vien == 0: in "Lớp vắng toàn bộ...", kết thúc việc nhập lớp này.
# iv. Nếu so_hoc_vien >= 20: in "Lớp học ổn định".
# v. Nếu 0 < so_hoc_vien < 20: in "Lớp cần được nhắc nhở theo dõi".

# (2) Triển khai code

# Hệ thống đánh giá sĩ số lớp học - Rikkei Education

so_luong_chi_nhanh = int(input("Nhập số lượng chi nhánh: "))

for i in range(1, so_luong_chi_nhanh + 1):
    print(f"\nChi nhánh {i}:")
    
    # Mỗi chi nhánh có 2 lớp học
    for j in range(1, 3):
        while True:
            try:
                so_hoc_vien = int(input(f"Nhập số học viên đi học của lớp {j}: "))
                
                # Bẫy 1: Số học viên âm
                if so_hoc_vien < 0:
                    print("Số học viên không hợp lệ. Vui lòng nhập lại.")
                    continue # Bắt buộc nhập lại
                
                # Bẫy 2: Lớp vắng toàn bộ
                elif so_hoc_vien == 0:
                    print(f"Chi nhánh {i} - Lớp {j}: Lớp vắng toàn bộ. Bỏ qua kiểm tra trạng thái.")
                    break
                
                # Đánh giá trạng thái lớp
                elif so_hoc_vien >= 20:
                    print(f"Chi nhánh {i} - Lớp {j}: Lớp học ổn định")
                    break
                else:
                    print(f"Chi nhánh {i} - Lớp {j}: Lớp cần được nhắc nhở theo dõi")
                    break
                    
            except ValueError:
                print("Dữ liệu không hợp lệ. Vui lòng nhập số nguyên.")