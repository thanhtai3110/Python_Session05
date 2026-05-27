# Phân tích lỗi

# Vấn đề nằm ở phạm vi (scope) và vị trí đặt biến total_students. Trong code của thực tập sinh, biến total_students được khởi tạo bên ngoài vòng lặp duyệt chi nhánh.

# Trace code:

# Chi nhánh 1:
# Hệ thống bắt đầu với total_students = 0. Sau khi cộng dồn 3 lớp (30 + 25 + 28), kết quả là 83. Vì biến nằm ngoài vòng lặp, giá trị 83 này được giữ nguyên.
# Chi nhánh 2:
# Khi vòng lặp chuyển sang Chi nhánh 2, biến total_students không được đặt lại về 0. Nó đang mang giá trị 83. Sau khi cộng thêm 60 học viên của Chi nhánh 2 (20 + 22 + 18), hệ thống tính:
# 83+60=143
# Chi nhánh 3:
# Tương tự, biến total_students đang là 143. Sau khi cộng thêm 97 học viên của Chi nhánh 3 (35 + 32 + 30), hệ thống tính:
# 143+97=240

# Kết luận:
# Do biến total_students không được “reset” (đặt lại về 0) mỗi khi bắt đầu một chi nhánh mới, nó đã tích lũy kết quả của tất cả các chi nhánh trước đó.

# Sửa lỗi

# Để sửa lỗi này, chúng ta cần đưa việc khởi tạo total_students = 0 vào bên trong vòng lặp duyệt chi nhánh. Như vậy, mỗi khi bắt đầu một chi nhánh mới, bộ đếm sẽ luôn bắt đầu từ 0.
num_branches = 3
num_classes = 3

for i in range(1, num_branches + 1):
    # Đặt biến tổng vào đây để reset về 0 cho mỗi chi nhánh mới
    total_students = 0 
    
    print(f"--- Nhập dữ liệu cho Chi nhánh {i} ---")
    for j in range(1, num_classes + 1):
        students = int(input(f"Nhập số học viên lớp {j}: "))
        total_students += students
    
    # Hiển thị kết quả sau khi kết thúc 1 chi nhánh
    print(f"Chi nhánh {i}: {total_students} học viên")
    print("-" * 30)