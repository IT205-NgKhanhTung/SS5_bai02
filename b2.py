SO_CHI_NHANH = 3
SO_THANG = 3

doanh_thu_cac_chi_nhanh = []

for i in range(SO_CHI_NHANH):
    doanh_thu_theo_thang = []
    for j in range(SO_THANG):
        so_tien = int(input(f"Nhập doanh thu Chi nhánh {i + 1}, Tháng {j + 1}: "))
        doanh_thu_theo_thang.append(so_tien)
    doanh_thu_cac_chi_nhanh.append(doanh_thu_theo_thang)

print("\nKết quả")
for i in range(SO_CHI_NHANH):
    for j in range(SO_THANG):
        print(f"Chi nhánh {i + 1}, Tháng {j + 1}: {doanh_thu_cac_chi_nhanh[i][j]} triệu đồng")
