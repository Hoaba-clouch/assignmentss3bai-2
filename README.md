# Xử lý danh sách sách theo trạng thái

## Giới thiệu
Bài tập này yêu cầu xây dựng một ứng dụng web nhỏ sử dụng Flask để quản lý danh sách sách. Mục tiêu là tạo ra hai API endpoint để lọc sách dựa trên trạng thái "có sẵn" (is_available) của chúng.

## Chức năng
Ứng dụng cung cấp hai API endpoint:
- `GET /books/available`: Trả về danh sách tất cả các cuốn sách hiện đang có sẵn trong thư viện (`is_available == True`).
- `GET /books/borrowed`: Trả về danh sách tất cả các cuốn sách hiện đang được mượn (`is_available == False`).

Dữ liệu sách được lấy từ một danh sách cố định trong mã nguồn. Việc lọc dữ liệu được thực hiện bằng cách sử dụng list comprehension.

## Hướng dẫn chạy chương trình

### 1. Cài đặt Flask
Đảm bảo bạn đã cài đặt Flask. Nếu chưa, bạn có thể cài đặt bằng pip:
```bash
pip install Flask
```

### 2. Chạy ứng dụng
Lưu mã nguồn vào một file có tên `app.py`. Sau đó, chạy file này từ terminal:
```bash
python app.py
```
Ứng dụng sẽ khởi động và lắng nghe trên cổng mặc định (thường là `http://127.0.0.1:5000`).

### 3. Kiểm tra API
Mở trình duyệt hoặc sử dụng công cụ như Postman/curl để kiểm tra các endpoint:
- **Lấy sách có sẵn:**
  `http://127.0.0.1:5000/books/available`
- **Lấy sách đang được mượn:**
  `http://127.0.0.1:5000/books/borrowed`