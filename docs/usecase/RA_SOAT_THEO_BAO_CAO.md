# Rà soát UC theo bài báo cáo

Nguồn chuẩn do người dùng xác nhận: `C:/Users/Admin/Desktop/PTHT_ThietKe_CSDL/DACK/1350080152_NguyenThanhLuan_13CNTT3_hoanthien - Copy.docx`.

Ngày rà soát: 16/11/2026. Đây là đối chiếu với nội dung báo cáo, không phải với mã nguồn hay hướng dẫn sử dụng phần mềm.

## Kết luận

`UseCase_LuluTrello_BaoCao.drawio` trong thư mục này chưa phù hợp với báo cáo. Bản trước được tạo theo phần mềm hiện tại và có nhiều chức năng ngoài phạm vi thiết kế của bài. Không nên chèn bản đó vào báo cáo khi chưa sửa các điểm dưới đây.

Sơ đồ `DACK/PTTKHTT/LuluTrello-Use-Case.drawio` cũng chưa khớp báo cáo: còn nhóm chức năng mở rộng, gộp Owner/Leader cho quản lý thành viên, nối Member với xóa công việc, thiếu quản lý danh sách và có hai đường nối nhầm giữa các UC.

## Đối chiếu bản vừa tạo trong LuluTrello

| Hạng mục | Nội dung bài báo cáo | Điểm cần sửa trong UC |
|---|---|---|
| Đăng nhập | UC-01: đăng nhập lần đầu tự tạo tài khoản sau xác minh | Không mặc định tách đăng ký thành UC độc lập. Đưa yêu cầu mã và xác minh vào đặc tả đăng nhập; không dùng include để biểu diễn thứ tự gửi mã rồi nhập mã. |
| Thành viên | Mục 1.5, FR-04, UC-04: chỉ Owner thêm tài khoản đã tồn tại, đổi vai trò và loại thành viên khác | Bỏ lời mời và chấp nhận/từ chối lời mời. Nối ba thao tác thêm/đổi vai trò/loại thành viên với Owner. |
| Sắp xếp danh sách | Mục 1.5, FR-05, UC-05: Owner/Leader/Member tạo, sửa và sắp xếp | Bổ sung sắp xếp danh sách; đây là chức năng có trong báo cáo. |
| Xóa danh sách | Quyết định thống nhất, BR-06, UC-05: chỉ Owner/Leader và chỉ khi danh sách rỗng | Tách xóa khỏi nhóm thao tác Member. Không mô tả xóa danh sách kèm xóa mọi thẻ. |
| Thẻ và trạng thái | BR-04 và mục 4.5: trạng thái lấy từ tên danh sách, không có status độc lập | Mô tả di chuyển thẻ giữa danh sách trong cùng bảng và thay đổi thứ tự; không dùng mô hình tab danh sách chứa năm cột trạng thái cố định. |
| Xóa thẻ | Mục 1.5, UC-06: Owner/Leader | Giữ quyền này, không nối Member với xóa thẻ. |
| Sửa/xóa bảng | UC-03: Owner/Leader sửa tên/mô tả; chỉ Owner xóa | Tách hai mục tiêu để không hiểu nhầm Leader được xóa bảng. |
| Xem/đồng bộ | BR-11, FR-08, UC-08: mọi thành viên có quyền xem; cập nhật sau khi lưu thành công; kết nối lại phải tải lại | Giữ xem bảng và nhận cập nhật; không đồng nhất thông báo đồng bộ với thông báo Zalo. |
| Đăng xuất | UC-09: vô hiệu phiên, đóng kết nối bảng, xóa trạng thái và trở về đăng nhập | Thể hiện đầy đủ trong đặc tả, không chỉ xóa token phía trình duyệt. |
| Tính năng mở rộng | Hướng phát triển: lời mời, giao việc, hạn, bình luận, tệp; các tích hợp Calendar/Zalo/GitHub cần đặc tả riêng | Bỏ khỏi sơ đồ phạm vi cốt lõi các UC lời mời, giao việc, hạn, bình luận, tệp, slide và Zalo. Chưa có actor/đặc tả Admin tương ứng trong phần yêu cầu cốt lõi. Riêng GitHub có mâu thuẫn nội bộ cần thống nhất trước. |
| Hồ sơ cá nhân | Không có trong FR-01–FR-09 và UC-01–UC-09 | Chưa đưa vào sơ đồ cốt lõi nếu chưa bổ sung yêu cầu/đặc tả trong bài. |

## Bộ UC và actor phù hợp phần đặc tả hiện có

| Mã trong báo cáo | Mục tiêu thể hiện | Actor |
|---|---|---|
| UC-01 | Đăng nhập OTP | Người dùng chưa đăng nhập; dịch vụ email |
| UC-02 | Xem danh sách bảng, tạo bảng; mở bảng theo quyền | Người dùng đã đăng nhập; mở nội dung yêu cầu tư cách thành viên |
| UC-03a | Cập nhật tên/mô tả bảng | Owner, Leader |
| UC-03b | Xóa bảng và dữ liệu con | Owner |
| UC-04 | Thêm tài khoản tồn tại, đổi vai trò, loại thành viên khác | Owner |
| UC-05a | Thêm, sửa, sắp xếp danh sách | Owner, Leader, Member |
| UC-05b | Xóa danh sách rỗng | Owner, Leader |
| UC-06a | Tạo/sửa thẻ | Owner, Leader, Member |
| UC-06b | Xóa thẻ | Owner, Leader |
| UC-07 | Di chuyển/sắp xếp thẻ trong cùng bảng | Owner, Leader, Member |
| UC-08 | Xem bảng và nhận cập nhật; xem chi tiết thẻ | Owner, Leader, Member, Viewer |
| UC-09 | Đăng xuất | Người dùng đã đăng nhập |

Các hậu tố a/b chỉ dùng để tách quyền khi vẽ; không phải tự ý đánh số lại các UC của báo cáo.

Actor trung gian “Thành viên có quyền xem”, “Người chỉnh sửa nội dung”, “Người quản lý nội dung” có thể dùng để giảm đường nối như mục 2.2 đề xuất. Chúng là nhóm quyền phân tích, không phải vai trò nghiệp vụ mới. Quản lý thành viên và xóa bảng vẫn chỉ nối Owner.

## Mâu thuẫn cần sửa trong chính bài báo cáo

1. Phần phạm vi và tiêu đề UC-01 có GitHub, nhưng bảng quyết định thống nhất chỉ chọn email/OTP và phần hướng phát triển lại đặt GitHub vào tích hợp cần đặc tả sau. UC-01 hiện còn mô tả “dịch vụ email và github gửi mã”. Cần chọn rõ: chỉ OTP email trong phạm vi cốt lõi, hoặc tách GitHub thành phương án đăng nhập có luồng riêng. Không thể khẳng định GitHub đúng luồng chỉ bằng sơ đồ hiện tại.
2. Phần thu thập yêu cầu vừa nói chưa có bằng chứng khảo sát thực địa, vừa thêm đoạn “kết quả sau khảo sát”. Đây không phải lỗi đường nối UC, nhưng cần thống nhất cách trình bày nguồn yêu cầu.

## Lỗi cụ thể ở sơ đồ có sẵn trong DACK/PTTKHTT

- Actor “Chủ bảng / trưởng nhóm” bị gộp trong quản lý thành viên, trong khi báo cáo chỉ cho Owner quản lý thành viên.
- Actor “Thành viên bảng” nối tới xóa công việc, trong khi Member/Viewer không có quyền đó.
- Đường “Cập nhật tên và ảnh đại diện” — “Tạo bảng làm việc mới” nối nhầm UC; tạo bảng phải nối người dùng đã đăng nhập.
- Đường “Nhận và xác minh mã OTP” — “Tải tệp đính kèm lên công việc” nối nhầm UC.
- Thiếu quản lý danh sách và đăng xuất; thiếu UC xóa bảng, đổi vai trò thành viên theo báo cáo.
- Nhiều chức năng mở rộng chưa có đặc tả trong phạm vi báo cáo: Calendar, Zalo, slide, giao việc, tệp, bình luận, thời hạn và Admin.

Chưa chỉnh nội dung báo cáo Word hoặc ghi đè các sơ đồ trong lần rà soát này.
