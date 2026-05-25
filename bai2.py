transaction = "  nguyEN vAn a | PYTHON-01 | 15000000 | paid  "
transaction = transaction.strip()
parts = transaction.split("|")
student_name = parts[0].strip().title()
course_code = parts[1].strip().upper()
amount = int(parts[2].strip())
status = parts[3].strip().upper()
print("học viên:", student_name)
print("khóa học:", course_code)
print(f"số tiền: {amount:,} vnd")
print("trạng thái:", status)
# giải thích
# transaction.strip() không làm thay đổi trực tiếp chuỗi ban đầu bởi vì chuỗi python có tính bất biến không thể thay đổi thêm sửa xoá sau khi đã khởi tạo
# Chuỗi giao dịch thực tế được phân tách bằng ký tự " | "
# transaction.split("-") là sai vì dấu - không phải dấu phân cách chính của dữ liệu
# sau khi tách bị lệch tên học viên bị dính với mã khóa học dữ liệu không còn đủ 4 phần
# sau khi tách chuỗi mỗi phần vẫn còn khoảng trắng 
# cần chuyển amount từ chuỗi sang số trước khi định dạng tiền vì sau khi split() dữ liệu đều là chuỗi