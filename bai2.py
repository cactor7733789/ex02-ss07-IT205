transaction = "   nguYEN vAn a | PYTHON-01 | 15000000 | paid   "

# Xóa khoảng trắng hai đầu chuỗi giao dịch
transaction = transaction.strip()

# Tách chuỗi giao dịch theo dấu |
parts = transaction.split("|")

# Chuẩn hóa từng phần dữ liệu
student_name = parts[0].strip().title()
course_code = parts[1].strip()
amount = int(parts[2].strip())
status = parts[3].strip().upper()

# Hiển thị báo cáo
print("Học viên:", student_name)
print("Khóa học:", course_code)
print("Số tiền:", f"{amount:,} VND")
print("Trạng thái:", status)