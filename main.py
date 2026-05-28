# ==========================================
# HỆ THỐNG QUẢN LÝ DOANH THU CHI NHÁNH
# ==========================================

# Danh sách lưu doanh thu
doanh_thu = []

# Nhập dữ liệu doanh thu
for chi_nhanh in range(3):

    print(f"\n===== Chi nhánh {chi_nhanh + 1} =====")

    doanh_thu_thang = []

    # Nhập doanh thu từng tháng
    for thang in range(3):

        tien = int(
            input(
                f"Nhập doanh thu Chi nhánh {chi_nhanh + 1}, tháng {thang + 1}: "
            )
        )

        doanh_thu_thang.append(tien)

    doanh_thu.append(doanh_thu_thang)

# ==========================================
# HIỂN THỊ BÁO CÁO
# ==========================================

print("\n========== BÁO CÁO DOANH THU ==========")

# Duyệt từng chi nhánh trước
for chi_nhanh in range(3):

    print(f"\nChi nhánh {chi_nhanh + 1}:")

    # Trong mỗi chi nhánh duyệt từng tháng
    for thang in range(3):

        print(
            f"Tháng {thang + 1}: "
            f"{doanh_thu[chi_nhanh][thang]} triệu đồng"
        )