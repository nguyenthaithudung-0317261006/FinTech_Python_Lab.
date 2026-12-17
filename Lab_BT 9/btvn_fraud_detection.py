logs = [
    ("08:00:00", "Thành công", "192.168.1.1"),
    ("08:05:12", "Thất bại", "113.190.23.5"),
    ("08:05:15", "Thất bại", "113.190.23.5"),
    ("08:05:20", "Thất bại", "113.190.23.5"),
    ("09:15:00", "Thành công", "192.168.1.1")
]

# Yêu cầu 1: Lấy danh sách IP đăng nhập thất bại
ip_that_bai = [log[2] for log in logs if log[1] == "Thất bại"]
print("Danh sách IP thất bại:", ip_that_bai)

# Yêu cầu 2: Kiểm tra số lần thất bại
if len(ip_that_bai) >= 3:
    print("TÀI KHOẢN BỊ KHÓA TẠM THỜI DO ĐĂNG NHẬP SAI NHIỀU LẦN!")
