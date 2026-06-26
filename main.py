# Trace luồng xử lý khi gọi /getStudents:

# Khi frontend gửi một HTTP request với method GET đến endpoint /getStudents.

# FastAPI định tuyến (route) request này vào hàm get_students().

# Bên trong hàm, biến students (đang là một Python list: ["An", "Binh", "Cuong"]) bị ép kiểu thành chuỗi bằng hàm str(students).

# Sau đó, chuỗi này được nối với chuỗi "Danh sach sinh vien: " tạo thành một string duy nhất: "Danh sach sinh vien: ['An', 'Binh', 'Cuong']".

# FastAPI nhận kết quả trả về là một chuỗi (string) nên tự động bọc nó vào response body dưới dạng JSON string ("Danh sach sinh vien: ['An', 'Binh', 'Cuong']") kèm theo Header content-type: application/json.

# Vì sao FastAPI không nên trả về string trong API JSON?:

# Sai cấu trúc dữ liệu: Frontend (React, Vue, Angular,...) kỳ vọng nhận được một mảng (JSON Array / List) để có thể dùng các hàm như .map() hoặc v-for duyệt qua từng sinh viên và hiển thị lên giao diện.

# Khó parsed (phân tách) dữ liệu: Khi nhận về một chuỗi dạng "Danh sach sinh vien: ['An',...]", frontend không thể dùng JSON.parse() một cách trực tiếp được vì chuỗi này chứa văn bản thuần túy ở đầu, buộc họ phải dùng các kỹ thuật cắt chuỗi (string manipulation) rất thủ công và dễ lỗi.

# Lỗi trong thiết kế REST endpoint (Naming Convention):

# Sử dụng động từ trên URL: Endpoint đang đặt tên là /getStudents. Theo chuẩn RESTful, URL chỉ nên đại diện cho tài nguyên (Resources) bằng các danh từ (số nhiều).

# Hành động "lấy" (get) đã được thể hiện rõ ràng qua HTTP Method là GET. Việc viết /getStudents vừa dư thừa vừa đi ngược lại nguyên lý thiết kế REST.

from fastapi import FastAPI

app = FastAPI()

# Dữ liệu giả lập
students = ["An", "Binh", "Cuong"]

# Sửa endpoint theo chuẩn RESTful (Dùng danh từ số nhiều)
@app.get("/students")
def get_students():
    # Trả về trực tiếp Python list, FastAPI sẽ tự động ép kiểu thành JSON Array
    return students
