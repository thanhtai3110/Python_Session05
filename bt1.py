# 1. Phân tích lỗi
# Vì sao cách duyệt này khiến báo cáo không gom dữ liệu theo từng chi nhánh?
# Trong lập trình với vòng lặp lồng nhau, vòng lặp ngoài sẽ hoàn thành một vòng lặp hoàn chỉnh trước khi vòng lặp trong được thực hiện hết số lần lặp của nó. Khi thực tập sinh đặt vòng lặp tháng ra ngoài, chương trình sẽ ưu tiên xử lý "Tháng 1 của tất cả các chi nhánh", sau đó mới sang "Tháng 2 của tất cả các chi nhánh". Điều này phá vỡ cấu trúc gom nhóm theo từng chi nhánh.

# Theo yêu cầu nghiệp vụ, vòng lặp ngoài nên duyệt theo: Chi nhánh.

# Vòng lặp trong nên duyệt theo: Tháng.

# 2. Sửa lỗi
# Để chương trình hiển thị đúng thứ tự (gom đủ 3 tháng của Chi nhánh 1, rồi đến Chi nhánh 2...), ta cần tráo đổi vị trí của hai vòng lặp. Dưới đây là code mẫu bằng ngôn ngữ Python:


# Giả sử ta có danh sách chi nhánh và tháng
so_luong_chi_nhanh = 3
so_luong_thang = 3

# Mảng lưu trữ dữ liệu
du_lieu_doanh_thu = []

# --- PHẦN NHẬP DỮ LIỆU ---
# Duyệt chi nhánh trước để nhập theo đúng cấu trúc mong muốn
for i in range(1, so_luong_chi_nhanh + 1):
    thong_tin_chi_nhanh = []
    for j in range(1, so_luong_thang + 1):
        doanh_thu = input(f"Nhập doanh thu Chi nhánh {i}, tháng {j}: ")
        thong_tin_chi_nhanh.append(doanh_thu)
    du_lieu_doanh_thu.append(thong_tin_chi_nhanh)

# --- PHẦN HIỂN THỊ BÁO CÁO ---
print("\n-------------- Kết quả --------------")
# Vòng lặp ngoài duyệt theo chi nhánh
for i in range(len(du_lieu_doanh_thu)):
    # Vòng lặp trong duyệt theo tháng của chi nhánh đó
    for j in range(len(du_lieu_doanh_thu[i])):
        print(f"Chi nhánh {i+1}, tháng {j+1}:{du_lieu_doanh_thu[i][j]} triệu đồng")