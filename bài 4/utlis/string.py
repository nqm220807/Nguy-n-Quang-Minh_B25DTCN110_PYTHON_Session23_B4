def normalize_student_names(records):
    if not records:
        print("Hệ thống chưa có dữ liệu sinh viên.")
        return

    print("\n--- CHUẨN HÓA TÊN SINH VIÊN ---")
    for s in records:
        name = s["name"]
        name = " ".join(name.strip().split())
        s["name"] = name.title()

        print(f"{s['student_id']}: {s['name']}")

    print("Đã chuẩn hóa toàn bộ tên sinh viên.")