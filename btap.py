students = []


def get_rank(avg):
    if avg < 5:
        return "Yếu"
    elif avg < 7:
        return "Trung Bình"
    elif avg < 8:
        return "Khá"
    return "Giỏi"


while True:
    print("""
========== QUẢN LÝ SINH VIÊN ==========
1. Hiển thị danh sách sinh viên
2. Thêm mới sinh viên
3. Cập nhật thông tin sinh viên
4. Xóa sinh viên
5. Tìm kiếm sinh viên
6. Sắp xếp danh sách sinh viên
7. Thống kê điểm TB
8. Liệt kê SV điểm TB cao nhất/thấp nhất
9. Phân loại học lực
10. Thoát
======================================
""")

    choice = input("Nhập lựa chọn: ")

    if choice == "1":
        if len(students) == 0:
            print("Danh sách trống")
        else:
            print(f"{'Mã SV'}{'Tên'}{'Toán'}{'Lý'}{'Hóa'}{'TB'}{'Xếp loại'}")
            for student in students:
                print(
                    f"{student['id']:}"
                    f"{student['ten']:}"
                    f"{student['diem_toan']:}"
                    f"{student['diem_ly']:}"
                    f"{student['diem_hoa']:}"
                    f"{student['diem_tb']:.2f}"
                    f"{student['xep_loai']:}"
                )

    elif choice == "2":
        student_id = input("Nhập mã SV: ").strip().upper()

        flag = False
        for student in students:
            if student["id"] == student_id:
                flag = True
                break

        if flag:
            print("Mã sinh viên đã tồn tại")
        else:
            name = input("Nhập tên: ")

            math = float(input("Điểm Toán: "))
            physics = float(input("Điểm Lý: "))
            chemistry = float(input("Điểm Hóa: "))

            if not (0 <= math <= 10 and 0 <= physics <= 10 and 0 <= chemistry <= 10):
                print("Điểm không hợp lệ")
            else:
                avg = round((math + physics + chemistry) / 3, 2)

                students.append({
                    "id": student_id,
                    "ten": name,
                    "diem_toan": math,
                    "diem_ly": physics,
                    "diem_hoa": chemistry,
                    "diem_tb": avg,
                    "xep_loai": get_rank(avg)
                })

                print("Thêm thành công")

    elif choice == "3":
        student_id = input("Nhập mã SV cần cập nhật: ").strip().upper()

        flag = False

        for student in students:
            if student["id"] == student_id:
                flag = True

                student["diem_toan"] = float(input("Điểm Toán mới: "))
                student["diem_ly"] = float(input("Điểm Lý mới: "))
                student["diem_hoa"] = float(input("Điểm Hóa mới: "))

                avg = round(
                    (student["diem_toan"] +
                     student["diem_ly"] +
                     student["diem_hoa"]) / 3, 2
                )

                student["diem_tb"] = avg
                student["xep_loai"] = get_rank(avg)

                print("Cập nhật thành công")
                break

        if not flag:
            print("Không tìm thấy sinh viên")

    elif choice == "4":
        student_id = input("Nhập mã SV cần xóa: ").strip().upper()

        flag = False

        for i in range(len(students)):
            if students[i]["id"] == student_id:
                flag = True

                confirm = input("Bạn có chắc muốn xóa? (Y/N): ").strip().upper()

                if confirm == "Y":
                    students.pop(i)
                    print("Xóa thành công")
                else:
                    print("Đã hủy xóa")

                break

        if not flag:
            print("Không tìm thấy sinh viên")

    elif choice == "5":
        keyword = input("Nhập mã SV hoặc tên: ").lower()

        flag = False

        for student in students:
            if keyword in student["id"].lower() or keyword in student["ten"].lower():
                print(student)
                flag = True

        if not flag:
            print("Không tìm thấy sinh viên")

    elif choice == "6":
        print("""
1. Sắp xếp theo điểm TB giảm dần
2. Sắp xếp theo tên A-Z
""")

        sort_choice = input("Lựa chọn: ")

        if sort_choice == "1":
            students.sort(key=lambda x: x["diem_tb"], reverse=True)
            print("Đã sắp xếp theo điểm TB giảm dần")

        elif sort_choice == "2":
            students.sort(key=lambda x: x["ten"])
            print("Đã sắp xếp theo tên A-Z")

        else:
            print("Lựa chọn không hợp lệ")

    elif choice == "7":
        gioi = 0
        kha = 0
        tb = 0
        yeu = 0

        for student in students:
            if student["xep_loai"] == "Giỏi":
                gioi += 1
            elif student["xep_loai"] == "Khá":
                kha += 1
            elif student["xep_loai"] == "Trung Bình":
                tb += 1
            else:
                yeu += 1

        print("Giỏi:", gioi)
        print("Khá:", kha)
        print("Trung Bình:", tb)
        print("Yếu:", yeu)

    elif choice == "8":
        if len(students) == 0:
            print("Danh sách trống")
        else:
            max_avg = max(student["diem_tb"] for student in students)
            min_avg = min(student["diem_tb"] for student in students)

            print("\n=== Sinh viên điểm TB cao nhất ===")
            for student in students:
                if student["diem_tb"] == max_avg:
                    print(student)

            print("\n=== Sinh viên điểm TB thấp nhất ===")
            for student in students:
                if student["diem_tb"] == min_avg:
                    print(student)

    elif choice == "9":
        for student in students:
            student["xep_loai"] = get_rank(student["diem_tb"])

        print("Phân loại học lực thành công")

        for student in students:
            print(student["id"], "-", student["ten"], "-", student["xep_loai"])

    elif choice == "10":
        print("Thoát chương trình")
        break

    else:
        print("Lựa chọn không hợp lệ")