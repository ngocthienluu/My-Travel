# 🌍 PROJECT OVERVIEW: TRAVEL LOG PRO

## 1. TỔNG QUAN DỰ ÁN (PROJECT SUMMARY)
**Travel Log Pro** là một hệ thống Web GIS (Geographic Information System) cá nhân hóa, được thiết kế để giúp người dùng ghi lại hành trình di chuyển và lưu trữ các địa điểm yêu thích trên bản đồ số. Ứng dụng tập trung vào trải nghiệm người dùng mượt mà, quản lý dữ liệu phân cấp và bảo mật thông tin tuyệt đối.

---

## 2. KIẾN TRÚC HỆ THỐNG (SYSTEM ARCHITECTURE)

Dự án tuân thủ mô hình **Decoupled Client-Server**, cho phép Backend và Frontend hoạt động độc lập và giao tiếp qua chuẩn RESTful API.

### 🧩 Backend (The Engine - FastAPI)
Backend được xây dựng theo kiến trúc phân lớp (**Layered Architecture**) để tách biệt các trách nhiệm:
* **Database Layer (`database.py`)**: Sử dụng **SQLAlchemy ORM** để quản lý kết nối PostgreSQL. Cung cấp `SessionLocal` cho các tác vụ truy vấn dữ liệu.
* **Model Layer (`models/`)**: Định nghĩa cấu trúc vật lý của các bảng trong cơ sở dữ liệu, quy định các ràng buộc (Constraints) và mối quan hệ (Relationships).
* **Schema Layer (`schemas/`)**: Sử dụng **Pydantic** để thực hiện Data Validation. Đây là lớp bảo vệ đảm bảo dữ liệu gửi lên từ Client luôn đúng định dạng và dữ liệu trả về không bị thừa thông tin nhạy cảm.
* **Router Layer (`routers/`)**: Chứa các "Endpoint" (điểm cuối) của API. Đây là nơi thực thi Logic nghiệp vụ và kiểm soát quyền truy cập của người dùng.
* **Security Layer (`security.py`)**: Chăm sóc phần "lễ tân" bảo mật: Mã hóa mật khẩu bằng `Bcrypt` và xác thực phiên làm việc bằng `JWT` (JSON Web Token).

### 🎨 Frontend (The Interface - Vanilla JS & Tailwind CSS)
* **Map Engine**: Tích hợp thư viện **Leaflet JS** để hiển thị bản đồ nền OpenStreetMap, xử lý Marker và tọa độ địa lý thực tế.
* **UI Framework**: Sử dụng **Tailwind CSS** để thiết kế giao diện theo phong cách **Glassmorphism** (trong suốt, hiện đại).
* **State Management**: Duy trì trạng thái đăng nhập thông qua `Access Token` được lưu trữ an toàn trong `LocalStorage`.

---

## 3. THIẾT KẾ CƠ SỞ DỮ LIỆU (DATABASE DESIGN)

Hệ thống sử dụng cơ sở dữ liệu quan hệ (RDBMS) với mối quan hệ **1-N (Một - Nhiều)** xuyên suốt 3 tầng thực thể:

### 📊 Thực thể & Quan hệ (ERD)
1.  **Users (Người dùng)**:
    * **Fields**: `id` (PK), `username`, `email`, `hashed_password`.
    * **Nhiệm vụ**: Là gốc của mọi dữ liệu. Một User có thể sở hữu nhiều thư mục hành trình.
2.  **Categories (Thư mục/Danh mục)**:
    * **Fields**: `id` (PK), `name`, `user_id` (FK).
    * **Nhiệm vụ**: Phân loại địa điểm (Vd: "Quán cà phê", "Chuyến đi Đà Lạt").
    * **Ràng buộc**: Liên kết trực tiếp với User. Khi User bị xóa, Category cũng bị xóa.
3.  **Places (Địa điểm cụ thể)**:
    * **Fields**: `id` (PK), `name`, `description`, `latitude`, `longitude`, `category_id` (FK), `user_id` (FK).
    * **Nhiệm vụ**: Lưu trữ tọa độ chính xác và thông tin mô tả.
    * **Ràng buộc**: `ON DELETE CASCADE` (Tự động xóa các địa điểm nếu thư mục cha bị xóa).

---

## 4. CHI TIẾT CÁC LỚP VÀ NHIỆM VỤ (LAYERS & RESPONSIBILITIES)

| Lớp (Layer) | Thành phần | Nhiệm vụ chính |
| :--- | :--- | :--- |
| **Presentation** | Frontend (JS/HTML) | Render bản đồ, bắt tọa độ GPS từ click, quản lý Sidebar Accordion và hiệu ứng FlyTo. |
| **Security** | JWT / Bcrypt | Mã hóa mật khẩu, cấp phát/giải mã Token để bảo vệ các API riêng tư. |
| **Business Logic** | Routers (FastAPI) | Tiếp nhận Request, kiểm tra quyền sở hữu dữ liệu (Ownership), thực thi CRUD. |
| **Validation** | Pydantic Schemas | Kiểm tra tính hợp lệ của dữ liệu đầu vào và định dạng dữ liệu đầu ra cho API. |
| **Data Access** | SQLAlchemy Models | Chuyển đổi dữ liệu từ Python sang SQL để làm việc với PostgreSQL. |

---

## 5. TỔNG QUAN CHỨC NĂNG (CORE FEATURES)

* **Authentication**: Đăng ký và đăng nhập bảo mật. Hệ thống tự động đá người dùng ra nếu Token hết hạn (Error 401).
* **Map Interaction**: Ghim vị trí bằng cách click trực tiếp lên bản đồ. Hệ thống tự lấy tọa độ GPS chính xác đến 6 chữ số thập phân.
* **Hierarchical Navigation**: Danh sách Sidebar dạng **Accordion**. Người dùng nhấn vào Folder để mở rộng hoặc thu gọn danh sách địa điểm bên trong.
* **FlyTo Location**: Khi nhấn vào một địa điểm trong danh sách, bản đồ sẽ thực hiện hiệu ứng bay mượt mà đến đúng tọa độ đó.
* **Full CRUD**: Người dùng có toàn quyền Thêm, Xem, Đổi tên Folder, Xóa Folder và Địa điểm.
* **Cascade Delete**: Cơ chế dọn dẹp dữ liệu thông minh, không để lại bản ghi "rác" trong Database khi Folder bị xóa.

---

## 6. TIẾN ĐỘ VÀ TRẠNG THÁI (CURRENT STATUS)

### ✅ Đã hoàn thành (Done)
- [x] Đóng gói môi trường phát triển với **Docker Compose** (Web App + Postgres).
- [x] Xây dựng hệ thống API hoàn chỉnh cho User, Category và Place.
- [x] Xử lý thành công lỗi ràng buộc Khóa ngoại (IntegrityError) khi xóa dữ liệu.
- [x] Giao diện **Map-Centric Full-screen** đạt độ thẩm mỹ cao.
- [x] Tương tác Sidebar Accordion đồng bộ hóa thời gian thực với Backend.

### 🛠️ Kế hoạch tiếp theo (To-do)
- [ ] **Image Upload**: Cho phép người dùng tải lên hình ảnh thực tế của địa điểm (Xử lý Static files).
- [ ] **Search & Filter**: Tìm kiếm địa điểm nhanh trên thanh Sidebar.
- [ ] **Alembic Migration**: Quản lý lịch sử thay đổi Database chuyên nghiệp.

- [ ] **Group of user**: Tạo nhóm các người dùng, có thể chia sẽ các địa điểm.

- [ ] **AI**: AI gợi ý địa điểm đi cho người dùng 
---
