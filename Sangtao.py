# Vòng lặp tổng bên ngoài để Kiosk chạy liên tục
while True:
    print("\n============================================================")
    print("   KIOSK HR: CẬP NHẬT HỒ SƠ & ĐÁNH GIÁ KPI")
    print("============================================================\n")
    
    # 1. Nhập toàn bộ thông tin của nhân viên trong một lượt
    employee_id = input("1. Enter Employee ID: ")
    employee_name = input("2. Enter Full Name: ")
    current_salary = float(input("3. Enter current Salary in VND (Number > 0): "))
    performance_score = float(input("4. Enter Performance Score (1.0 to 5.0): "))
    experience_years = int(input("5. Enter Year of Experience (Integer >= 0): "))
    
    # 2. NGƯỜI GÁC CỔNG: Kiểm tra tất cả các điều kiện lỗi cùng một lúc
    # Kiểm tra trống
    if employee_id == "" or employee_id == " " * len(employee_id):
        print("\n[!] LỖI: Mã nhân viên không được để trống. Vui lòng nhập lại cả lượt!")
        continue
        
    if employee_name == "" or employee_name == " " * len(employee_name):
        print("\n[!] LỖI: Họ tên không được để trống. Vui lòng nhập lại cả lượt!")
        continue
        
    # Kiểm tra các trường số
    if current_salary <= 0:
        print("\n[!] LỖI: Lương phải lớn hơn 0. Vui lòng nhập lại cả lượt!")
        continue
        
    if performance_score < 1.0 or performance_score > 5.0:
        print("\n[!] LỖI: Điểm KPI phải từ 1.0 đến 5.0. Vui lòng nhập lại cả lượt!")
        continue
        
    if experience_years < 0:
        print("\n[!] LỖI: Số năm kinh nghiệm không được âm. Vui lòng nhập lại cả lượt!")
        continue

    # 3. OUTPUT: Nếu vượt qua hết các câu lệnh if ở trên, tiến hành in kết quả
    print("\n------------------------------------------------------------")
    print("                      E-PROFILE CẬP NHẬT                     ")
    print("------------------------------------------------------------")
    print(f" - ID: {employee_id}")
    print(f" - Name: {employee_name}")
    print(f" - Salary: {int(current_salary)} VND")
    print(f" - KPI Score: {performance_score} / 5.0")
    print(f" - Experience: {experience_years} years")
    print("------------------------------------------------------------")
    print("                          IT SYSTEM LOG                     ")
    print("------------------------------------------------------------")
    print(f" employee_id         | {type(employee_id)}")
    print(f" employee_name       | {type(employee_name)}")
    print(f" current_salary      | {type(current_salary)}")
    print(f" performance_score   | {type(performance_score)}")
    print(f" experience_years    | {type(experience_years)}")
    print("============================================================")

    # 4. ĐIỀU HƯỚNG: Hỏi xem có muốn tiếp tục nhập người khác không
    user_choice = input("\nDo you want to enter another employee? (y/n): ")
    if user_choice == 'n' or user_choice == 'N':
        print("\nĐang tắt Kiosk... Tạm biệt!")
        break