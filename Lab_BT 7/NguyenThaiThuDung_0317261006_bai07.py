import datetime
import math
import random

# 1. Nhập dữ liệu đầu vào
von = float(input("Nhập số vốn ban đầu (triệu): "))
so_nam = int(input("Nhập số năm dự kiến nghỉ hưu: "))

# 2. Tính ngày hiện tại và ngày đáo hạn
hom_nay = datetime.datetime.now()
ngay_dao_han = hom_nay.replace(year=hom_nay.year + so_nam)

# 3. Chạy mô phỏng 10 kịch bản
ds_tai_san = []

for i in range(10):
  tien = von
  for nam in range(so_nam):
    lai_suat = random.uniform(-0.02, 0.12)
    tien = tien * (1 + lai_suat)

  # Làm tròn số tiền bằng thư viện math
  tien = math.floor(tien * 100) / 100
  ds_tai_san.append(tien)

# 4. In biên lai báo cáo
print("\n--- BIÊN LAI BÁO CÁO KẾ HOẠCH HƯU TRÍ ---")
print("Ngày lập kế hoạch:", hom_nay.strftime("%d/%m/%Y %H:%M:%S"))
print("Ngày đáo hạn hưu trí:", ngay_dao_han.strftime("%d/%m/%Y"))
print("Tài sản thấp nhất:", min(ds_tai_san), "triệu")
print("Tài sản cao nhất:", max(ds_tai_san), "triệu")
