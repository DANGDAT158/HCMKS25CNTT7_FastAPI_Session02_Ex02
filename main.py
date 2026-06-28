# Phần 1: Phân tích lỗi
# Câu 1: Endpoint hiện tại trong source code là gì?

# Endpoint hiện tại là:

# @app.get("/student")

# Điều này có nghĩa là API chỉ hoạt động khi client gửi yêu cầu:

# GET /student
# Câu 2: Vì sao khi gọi GET /students lại bị lỗi 404 Not Found?

# Trong source code chỉ khai báo:

# @app.get("/student")

# Nhưng khách hàng và frontend lại gọi:

# GET /students

# Do FastAPI không tìm thấy endpoint /students nên trả về lỗi:

# 404 Not Found

# Lỗi xảy ra vì đường dẫn API trong source code không trùng với đường dẫn mà frontend yêu cầu.

# Câu 3: Vì sao tên endpoint /student chưa phù hợp với yêu cầu lấy danh sách sinh viên?

# Endpoint:

# /student

# ở dạng số ít (singular), thường dùng để biểu diễn một sinh viên.

# Trong khi yêu cầu nghiệp vụ là lấy toàn bộ danh sách sinh viên, nên endpoint cần ở dạng số nhiều (plural):

# /students

# Đây cũng là quy ước RESTful phổ biến giúp API dễ hiểu và dễ mở rộng.

# Câu 4: Vì sao dòng return students[0] chưa đúng với yêu cầu nghiệp vụ?

# Giả sử dữ liệu:

# students = [
#     "An",
#     "Binh",
#     "Cuong"
# ]

# Nếu viết:

# return students[0]

# thì API chỉ trả về phần tử đầu tiên:

# "An"

# Trong khi yêu cầu của khách hàng là trả về toàn bộ danh sách sinh viên.

# Do đó phải trả về:

# return students

# để kết quả là:

# [
#     "An",
#     "Binh",
#     "Cuong"
# ]
# Câu 5: API đúng theo yêu cầu khách hàng nên có đường dẫn là gì?

# Đường dẫn đúng là:

# GET /students

from fastapi import FastAPI

app = FastAPI()

students = [
    "An",
    "Binh",
    "Cuong"
]

@app.get("/students")
def get_students():
    return students