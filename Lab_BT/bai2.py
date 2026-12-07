# Danh sách giá đóng cửa của cổ phiếu VIC trong 10 phiên giao dịch liên tiếp
vic_prices = [42000, 42500, 41800, 43000, 43500, 44000, 43800, 44500, 45000, 46000]

# 1. Trích xuất mảng phien_dau chứa giá của 4 phiên giao dịch đầu tiên
phien_dau = vic_prices[:4]
print("1. Giá 4 phiên giao dịch đầu tiên:", phien_dau)

# 2. Trích xuất mảng phien_cuoi chứa giá của 4 phiên giao dịch gần nhất (dùng chỉ mục âm)
phien_cuoi = vic_prices[-4:]
print("2. Giá 4 phiên giao dịch gần nhất:", phien_cuoi)

# 3. Trích xuất mảng phien_chan lấy dữ liệu giá ở vị trí chỉ mục chẵn (0, 2, 4, 6, 8)
phien_chan = vic_prices[::2]
print("3. Giá các phiên ở chỉ mục chẵn:", phien_chan)

# 4. Tính giá trung bình của 4 phiên gần nhất và so sánh với toàn bộ 10 phiên
tb_4_phien_cuoi = sum(phien_cuoi) / len(phien_cuoi)
tb_10_phien = sum(vic_prices) / len(vic_prices)

print(f"4. Giá trung bình 4 phiên gần nhất: {tb_4_phien_cuoi:,.0f}")
print(f"   Giá trung bình toàn bộ 10 phiên: {tb_10_phien:,.0f}")

if tb_4_phien_cuoi > tb_10_phien:
    print("-> Kết luận: Giá trung bình 4 phiên gần nhất LỚN HƠN giá trung bình 10 phiên.")
elif tb_4_phien_cuoi < tb_10_phien:
    print("-> Kết luận: Giá trung bình 4 phiên gần nhất NHỎ HƠN giá trung bình 10 phiên.")
else:
    print("-> Kết luận: Hai giá trị trung bình BẰNG NHAU.")
