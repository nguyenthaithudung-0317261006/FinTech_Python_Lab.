# 1.Khai báo danh sách tai_san chứa giá trị 6 tháng (đơn vị: VNĐ)
tai_san = [150000000, 162000000, 158000000, 170000000, 175000000, 180000000]

# 2.Tính toán bằng các hàm built-in và chỉ số danh sách
tong_so_thang = len(tai_san)
trung_binh_thang = sum(tai_san) / tong_so_thang

tai_san_cao_nhat = max(tai_san)
thang_cao_nhat = tai_san.index(tai_san_cao_nhat) + 1  # Cộng 1 vì chỉ số list bắt đầu từ 0

muc_tang_truong = tai_san[-1] - tai_san[0]  # Tài sản tháng 6 trừ tài sản tháng 1

# In kết quả ra màn hình
print(f"Tổng số tháng theo dõi: {tong_so_thang} tháng")
print(f"Giá trị tài sản trung bình hàng tháng: {trung_binh_thang:,.0f} VNĐ")
print(f"Tháng có tài sản cao nhất: Tháng {thang_cao_nhat} ({tai_san_cao_nhat:,.0f} VNĐ)")
print(f"Mức tăng trưởng tài sản từ Tháng 1 đến Tháng 6: {muc_tang_truong:,.0f} VNĐ")
