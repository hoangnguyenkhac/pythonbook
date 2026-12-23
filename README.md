# Sách Python — Trung tâm AI Robotic (v1.0.0)

Ứng dụng học lập trình Python tương tác dành cho học sinh THCS (Lớp 6–9), tổ chức và thực hiện bởi **Trung tâm AI Robotic**.

## Tính năng nổi bật

- **Cổng giới thiệu & phân quyền rõ ràng (`Admin` / `Học sinh`)**:
  - **Quản trị viên (`Admin`)**: Quản lý lớp học, cấp mã lớp tự động/tùy chọn, thêm/gán học sinh vào lớp, đặt lại mật khẩu và theo dõi tiến độ toàn lớp.
  - **Học sinh**: Đăng nhập bằng tài khoản (có thể tham gia lớp bằng mã lớp) và sử dụng đầy đủ không gian học tập chuẩn theo vai trò.
- **Tiến trình học trực quan làm trung tâm**:
  - Hiển thị ngay tổng tiến độ bài học, sao, XP, kho **Luyện nhanh theo dạng thử thách** và các thẻ **Thử thách Code**, **Đấu trường Nhớ**, **Trùm cuối** trong từng chương.
  - Mục lục mở sẵn toàn bộ chương để tra cứu nhanh.
- **Không gian học rộng rãi + Mô phỏng 3D/2D mở theo nhu cầu**:
  - Giao diện đọc – luyện tập rộng rãi, tối ưu cho cả máy tính và máy tính bảng (responsive).
  - Nút **Xem mô phỏng 3D / 2D** và nút chuyển nhanh chế độ `3D` / `2D` mở khung mô phỏng trực quan dạng popup và tự giải phóng WebGL khi đóng.
- **Luyện tập & chấm điểm Python ngay trên sách**:
  - **40 tệp nội dung** (Chương 0–8 gồm 31 bài học, Chương 9 gồm 5 dự án cuối sách, 4 phụ lục & 10 đề tổng hợp).
  - **67 ví dụ chạy được**, **203 thử thách lập trình** (Luyện tập, 🐞 Sửa lỗi, 🧩 Hoàn thiện mã, 🏆 Nâng cao, Dự án, Đề tổng hợp) và **623 test cases** chấm tự động qua **Pyodide Web Worker** + **CodeMirror 6**, kèm 3 cấp gợi ý.
  - **6 chế độ Trò chơi ghi nhớ** (Tổng hợp, ⚡ Đúng/Sai siêu tốc có Combo, 🔗 Ghép cặp Kiến thức, Xếp khối, Đoán kết quả, Điền chỗ trống, 🐞 Thợ săn lỗi) và **341 câu hỏi** chấm đáp án phía máy chủ.
- **Giấy chứng nhận chính thức khổ A4 ngang (PNG / PDF)**:
  - Đóng **mộc đỏ Công ty TNHH Giáo dục AI Robotic**, chức danh **Giám đốc Trung tâm: Nguyễn Minh Sơn**, kèm mã tra cứu chứng nhận hợp lệ.

## Cấu trúc thư mục

- `frontend/`: Ứng dụng giao diện (Vite + TypeScript + Three.js + CodeMirror 6 + Pyodide).
- `backend/`: Máy chủ API (Node.js + Fastify + TypeScript + PostgreSQL, tự động dùng lưu trữ cục bộ `backend/data/db.json` khi không cấu hình `DATABASE_URL`).

## Hướng dẫn chạy cục bộ

### 1. Chạy Backend (cổng `3001`)
```bash
cd backend
npm install
npm run build
npm start
```
Tài khoản quản trị mặc định được tạo sẵn khi khởi chạy lần đầu: `admin` / `admin123` (kèm lớp mẫu `PY6A-2026`).

### 2. Chạy Frontend (cổng `4173`)
```bash
cd frontend
npm install
python scripts/verify_content.py   # Kiểm chứng 100% ví dụ và 623 test cases
npm run build
npx vite preview --port 4173 --host 127.0.0.1
```

## Các nhóm API chính (`backend/`)
- Xác thực: `POST /auth/register`, `POST /auth/login`, `POST /auth/logout`, `GET /auth/me`
- Quản trị (`Admin` only): `GET /admin/overview`, `GET/POST/DELETE /admin/classes`, `GET/POST/PATCH/DELETE /admin/students`
- Học tập & Tiến độ: `GET/PUT /me/progress`, `POST /quiz/submit`, `POST /lessons/:id/complete`
- Chứng nhận: `POST /certificates`, `GET /certificates`, `GET /certificates/:code`
