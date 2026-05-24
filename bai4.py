"""  
input :
số lượng chi nhánh
số học viên đi học

output:
In trạng thái lớp học ngay sau khi nhập dữ liệu hợp lệ

Giải pháp
Dùng vòng lặp for để duyệt qua từng chi nhánh.
Mỗi chi nhánh có 2 lớp học => vòng lặp lồng cho lớp.

Với mỗi lớp:
Kiểm tra dữ liệu nhập:
Nếu âm => yêu cầu nhập lại cho đến khi hợp lệ.
Nếu bằng 0 => in thông báo và bỏ qua đánh giá.
Nếu > 0 => đánh giá theo quy tắc.
"""


branch_count = int(input("Nhập số lượng chi nhánh: "))

for branch in range(1, branch_count + 1):
    print(f"\nChi nhánh {branch}:")
    

    for classroom in range(1, 3):
        while True:  
            student_count = int(input(f"Nhập số học viên đi học của lớp {classroom}: "))
            
            if student_count < 0:
                print("Số học viên không hợp lệ. Vui lòng nhập lại.")
                continue
            
            if student_count == 0:
                print("Lớp vắng toàn bộ. Bỏ qua kiểm tra trạng thái.")
                break

            if student_count >= 20:
                print(f"Chi nhánh {branch} - Lớp {classroom}: Lớp học ổn định")
            else:
                print(f"Chi nhánh {branch} - Lớp {classroom}: Lớp cần được nhắc nhở theo dõi")
            
            break  
