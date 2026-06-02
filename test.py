employees = []
emp_id = 101 

while True:
    choice = (input(f"""
QUẢN LÝ NHÂN SỰ - STAFF MANAGER
1. Thêm nhân viên mới
2. Danh sách nhân viên
3. Tìm kiêm nhân viên (theo mã)
4. Xóa nhân viên khỏi hệ thông
5. Thoát chương trình
Mời bạn chọn chức năng (1-5):
""").strip())
    if choice == "":
        print("Lựa chọn không được rỗng!")
        continue

    elif not choice.isdigit():
        print("Lựa chọn phải là số!")
        continue

    choice = int(choice)
    if choice not in [1,2,3,4,5,6,7]:
        print("Lựa chọn phải từ 1-7")
        continue

    if choice == 1:
        name = input("Nhập tên nhân viên: ").strip()

        if name == "":
            print("Tên nhân viên không được để trống!")
            continue

        while True:
            salary = float(input("Nhập lương nhân viên: "))
            
            if salary < 0 or salary == "":
                print("Vui lòng nhập lại!")

            else:
                break

        new_emp = {
            "id": emp_id,
            "name": name,
            "salary": salary
        }
        
        employees.append(new_emp)
        print(f"Thêm nhân viên thành công! ID: [{emp_id}]")
        emp_id += 1

    elif choice == 2:

        if len(employees) == 0:
            print("Chưa có dữ liệu nhân sự!")
        else:
            print(f"{"ID":<8} | {"TÊN NHÂN VIÊN":<20} | {"MỨC LƯƠNG":<5} ")
            for emp in employees:
                print(f"{emp["id"]:<8} | {emp["name"]:<20} | {emp["salary"]:<5}")
                   

    elif choice == 3:
        
        id = int(input("Nhập id cần tìm: "))

        if id < 0:
            print("ID không được nhỏ hơn 0!")
            continue

        employee = next((emp for emp in employees if emp["id"] == id), None) 

        if employee:
            print("=== THÔNG TIN NHÂN VIÊN === ")
            print(employee)

        else:
            print("Không tìm thấy nhân viên có ID:", id)

    elif choice == 4:

        id = int(input("Nhập id cần xoá: "))

        if id < 0:
            print("ID không được nhỏ hơn 0!")
            continue

        employee = next((emp for emp in employees if emp["id"] == id), None) 

        if employee:
            employees.remove(employee)
            print("Đã xoá thành công nhân viên có ID:", id)

        else:
            print("Không tìm thấy nhân viên có ID:", id)

    elif choice == 5:
        print("Thoát chương trình")
        break