# Use case LuluTrello dùng cho báo cáo

Đối chiếu với mã nguồn trong workspace ngày 16/11/2026. File tham khảo ban đầu: `C:/Users/Admin/Downloads/UseCase_TongQuat2.drawio`.

- `UseCase_LuluTrello_BaoCao.drawio`: bản chỉnh sửa được bằng draw.io/diagrams.net, gồm 6 trang.
- `UseCase_LuluTrello_BaoCao.pdf`: bản xem và in.
- `UC_01.png` đến `UC_06.png`: ảnh từng trang để chèn vào Word.
- `build_diagrams.py`: nguồn tạo các tài liệu trên; chạy bằng Python có Pillow.

## Các trang

1. Tổng quát: nhóm chức năng và quan hệ kế thừa actor.
2. Tài khoản: xác thực bằng mã email/GitHub, hồ sơ, đăng xuất.
3. Bảng và thành viên: tạo bảng, phản hồi lời mời, các quyền quản lý bảng.
4. Danh sách và thẻ: nội dung công việc, giao việc, bình luận, tệp, hạn hoàn thành.
5. Tạo slide: chọn tài liệu, tạo dàn ý, duyệt dàn ý, xuất PowerPoint.
6. Quản trị và Zalo: quản trị hệ thống, báo cáo tiến độ và hỏi đáp qua Zalo.

Các UC tổng quát được nhóm để sơ đồ dễ đọc. Các bước có thứ tự được giải thích trong ghi chú của từng trang; đường nối actor–UC không biểu diễn thứ tự thực hiện.

## Quyền chính

Vai trò áp dụng riêng theo từng bảng. Admin là quyền hệ thống độc lập.

| Chức năng | Viewer | Member | Leader | Owner |
|---|---|---|---|---|
| Xem bảng, thành viên, chi tiết thẻ và tệp | Có | Có | Có | Có |
| Thêm/sửa/xóa danh sách | Không | Có | Có | Có |
| Thêm/sửa/di chuyển thẻ | Không | Có | Có | Có |
| Giao việc, bình luận, thêm/xóa tệp | Không | Có | Có | Có |
| Mời thành viên | Không | Member/Viewer | Leader/Member/Viewer | Leader/Member/Viewer |
| Sửa tên/mô tả bảng, đặt hạn, xóa thẻ | Không | Không | Có | Có |
| Gỡ người được giao qua API gỡ riêng | Không | Không | Có | Có |
| Gỡ thành viên khỏi bảng | Không | Không | Member/Viewer | Leader/Member/Viewer |
| Tạo và xuất slide | Không* | Không* | Có | Có |
| Xóa bảng, bật/tắt trợ lý Zalo | Không | Không | Không | Có |

*Admin có quyền truy cập bảng được tạo slide dù vai trò trên bảng là Member/Viewer. Admin không tự có quyền vào mọi bảng.

Member chỉ xóa bình luận do mình viết; Owner/Leader xóa được mọi bình luận trong bảng. Không gỡ Owner hoặc tự gỡ mình.

## Những thay đổi so với sơ đồ ban đầu

- Bỏ quên/đổi mật khẩu: ứng dụng dùng mã xác thực email và GitHub.
- Bỏ rời bảng, chuyển chủ bảng, di chuyển danh sách: chưa có luồng triển khai tương ứng.
- Chuyển “phân quyền thành viên” thành chọn vai trò khi mời. Chưa có đổi vai trò sau khi tham gia.
- Thêm Viewer, Admin, phản hồi lời mời, giao việc, hạn hoàn thành, bình luận, tệp, slide và Zalo.
- Sửa quyền mời/gỡ thành viên, sửa bảng, xóa danh sách và xóa thẻ theo guard và service thực tế.
- Thêm kế thừa actor, không bắt buộc mở chi tiết trước khi di chuyển thẻ.
- Không tách tải lại dữ liệu hay phát sự kiện realtime thành thao tác người dùng độc lập.
- Chuẩn hóa quan hệ `«include»`: đăng ký email và đăng nhập email đều kiểm tra mã xác thực. Yêu cầu gửi mã là thao tác riêng trước đó.

## Căn cứ đối chiếu và giới hạn

- `backend/src/auth/auth.service.ts`, `frontend/src/pages/Auth.jsx`: gửi mã, đăng ký, đăng nhập email/GitHub.
- `backend/src/common/constants/roles.ts`, `backend/src/common/guards/board-access.guard.ts`: mô hình vai trò và kế thừa quyền.
- `backend/src/boards/boards.controller.ts`, `backend/src/boards/boards.service.ts`: lời mời, vai trò khi mời, xóa bảng và gỡ thành viên.
- `backend/src/cards/cards.controller.ts`: danh sách tương ứng `cards`, cho phép CONTENT_EDITORS xóa danh sách.
- `backend/src/tasks/tasks.controller.ts`: thẻ tương ứng `tasks`; hạn, giao việc, bình luận, tệp và các quyền quản lý.
- `backend/src/slides/slides-access.guard.ts`: Owner, Leader hoặc Admin có quyền truy cập bảng được tạo slide. Một số chú thích controller và điều kiện giao diện hiện còn mô tả quyền hẹp hơn; sơ đồ dùng quyền được backend thực thi.
- `frontend/src/components/DeckModal.jsx`: chọn tài liệu → tạo dàn ý → duyệt/chỉnh sửa → xuất PowerPoint.
- `backend/src/admin/admin.controller.ts`, `backend/src/zalo/`: quản trị, thông báo và báo cáo Zalo.

API cập nhật thẻ hiện nhận cả `assignedMembers` từ Member; do đó Member có thể thay toàn bộ danh sách người được giao qua cập nhật thẻ, dù API gỡ một người riêng chỉ cho Owner/Leader. Sơ đồ ghi rõ giới hạn này, không tự thay đổi chính sách phân quyền trong code.

Đã kiểm tra XML: đủ 6 trang, ID không trùng và mọi đầu nối trỏ đến phần tử tồn tại. Đã xem các ảnh xuất để kiểm tra bố cục và chữ. Chưa chạy thử hành vi trên máy chủ/Firebase; tài liệu phản ánh mã nguồn đang có, không xác nhận trạng thái bản triển khai.
