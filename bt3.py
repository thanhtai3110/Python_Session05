# (1) Phân tích và thiết kế giải pháp
# Input
# Số lượng phòng học N (số nguyên).
# Số hàng R và số ghế C của mỗi phòng.
# Output
# Sơ đồ chỗ ngồi bằng dấu *.
# Thông báo lỗi nếu dữ liệu không hợp lệ.
# Giải pháp
# Dùng vòng lặp for để nhập từng phòng học.
# Dùng vòng lặp lồng nhau để in hình chữ nhật R × C bằng dấu *.
# Dùng if-elif-else để kiểm tra dữ liệu:
# Nếu N <= 0 → báo lỗi và kết thúc.
# Nếu R > 10 hoặc C > 10 → báo phòng quá lớn và dừng chương trình.
# Nếu R <= 0 hoặc C <= 0 → báo lỗi và bỏ qua phòng đó.
# Thuật toán (Pseudocode)
# Nhập N.
# Nếu N <= 0 → in lỗi và kết thúc.
# Lặp từ 1 → N:
# Nhập R, C.
# Nếu R > 10 hoặc C > 10 → dừng chương trình.
# Nếu R <= 0 hoặc C <= 0 → bỏ qua phòng.
# Ngược lại, dùng vòng lặp lồng nhau để in hình chữ nhật dấu *.
# 1. Nhập số lượng phòng
try:
    num_rooms = int(input("Nhập số lượng phòng học: "))
except ValueError:
    print("Số lượng phòng học không hợp lệ")
    exit()

if num_rooms <= 0:
    print("Số lượng phòng học không hợp lệ")
else:
    # Duyệt qua từng phòng
    for i in range(1, num_rooms + 1):
        print(f"\n--- Phòng {i} ---")
        try:
            rows = int(input("Nhập số hàng ghế: "))
            cols = int(input("Nhập số ghế mỗi hàng: "))
        except ValueError:
            print("Dữ liệu không hợp lệ. Bỏ qua phòng này")
            continue

        # Kiểm tra Bẫy 3: Phòng quá lớn
        if rows > 10 or cols > 10:
            print("Phòng quá lớn. Dừng nhập dữ liệu")
            break
        
        # Kiểm tra Bẫy 2: Dữ liệu không hợp lệ
        if rows <= 0 or cols <= 0:
            print("Dữ liệu phòng học không hợp lệ. Bỏ qua phòng này")
            continue
        
        # In sơ đồ ghế
        print(f"Sơ đồ phòng {i}:")
        for r in range(rows):
            print("*" * cols)