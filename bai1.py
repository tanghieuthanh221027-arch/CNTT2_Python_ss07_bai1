# code đã sửa
student_name = "  nguYEn vAn a  "
student_code = "  rk-001-python  "
email = "  student01@gmail.com  "

clean_student_name = student_name.strip().title()
clean_student_code = student_code.strip().upper()
clean_email = email.strip()

print(f'''
Họ tên : {clean_student_name}
Mã học viên : {clean_student_code}
Email : {clean_email}
''')

# các method đã sử dụng không thay đổi trực tiếp chuỗi ban đầu vì str là immutable 
# muốn xử lý thì gán lại biến mới cho những phương thức đã sử dụng 