import utlis.random as random_utils
from data.students import student_records
from utlis.string import (normalize_student_names)
from report.generattor import (display_student_scores,export_learning_report)

while True:
    print("""===== HỆ THỐNG TIỆN ÍCH HỌC TẬP RIKKEI ACADEMY =====
1. Xem danh sách sinh viên và điểm trung bình
2. Chuẩn hóa tên sinh viên
3. Sinh mã bài tập ngẫu nhiên
4. Xuất báo cáo học tập
5. Thoát chương trình
====================================================""")

    choice = input("Chọn chức năng (1-5): ")

    if choice == "1":
        display_student_scores( student_records)

    elif choice == "2":
        normalize_student_names(student_records)

    elif choice == "3":
        print("Mã bài tập của bạn là:",random_utils.generate_assignment_code())

    elif choice == "4":
        export_learning_report(student_records)
    
    elif choice == "5":
        print("Đã thoát chương trình!")
        break

    else:
        print("Chức năng không hợp lệ, vui lòng chọn từ 1 đến 5.")