grade_book = [
    {"id": "SV01", "name": "Nguyễn Văn A", "info": (8.5, 7.0)},
    {"id": "SV02", "name": "Trần Thị B", "info": (6.0, 9.0)}
]


def display_grades(book):
    for studen in book :
        toan,tieng_anh = studen["info"]
        avg = (toan + tieng_anh) / 2
        print(f"id : {studen['id']} | tên sinh viên {studen['name']} | toán {toan} | tiếng anh {tieng_anh} | điểm trung bình môn {avg}")
    
def add_student(book):
    new_id = input("nhập id nhân viên : ")
    for studen in book:
        if studen['id'] == new_id :
            print(f"id {new_id} đã tồn tại")
            return
    new_name = input("nhập tên sinh viên : ")
    new_toan = float(input("nhập điểm toán của bạn : "))
    new_tieng_anh = float(input("nhập điểm tiếng anh của bn : "))
    book.append({"id" : new_id ,"tên sinh viên" : new_name , "điểm toán" : new_toan ,"điểm tiéng anh" : new_tieng_anh})
    print(f"thêm nhân viên id {new_id} thành công")

def update_scores(book):
    id = input("nhập id muốn cập nhật điểm : ")
    for studen in book:
        if studen['id'] == id:
            toan = float(input("nhập điểm toán mới "))
            tieng_anh = float(input("nhập điểm tiếng anh mới "))

            studen['info'] = (toan,tieng_anh)
            print("cập nhật thành công")

def delete_student(book):
    id = input("nhập id muốn cập nhật điểm : ")
    for studen in book:
            if studen['id'] == id:
                book.remove(studen)
                print(f"đã cóa thành công sinh viên id {id}")
                return

while True :
    choice = input("""
    === HỆ THỐNG QUẢN LÝ ĐIỂM SỐ ===
        1. Xem bảng điểm học sinh
        2. Thêm hồ sơ học sinh mới
        3. Cập nhật điểm số
        4. Xóa hồ sơ học sinh
        5. Thoát chương trình
    ================================
    Chọn chức năng (1-5):
""")
    match choice:
        case "1" :
            display_grades(grade_book)
        case "2" :
            add_student(grade_book)
        case "3" :
            update_scores(grade_book)
        case "4" :
            delete_student(grade_book)
        case "5":
            print("thoát trương trình")
            break
        case _:
            print("nhập lại")
        