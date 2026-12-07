# SuyLuận — ứng dụng chăm sóc máy tính

Mã nguồn: [abhishek4418-blip/hcg](https://github.com/abhishek4418-blip/hcg).

Frontend được xây theo hướng sản phẩm dành cho người dùng cuối. Phiên bản 0.3 bổ sung thư viện nội dung và hệ tri thức cho 12 nhóm vấn đề.

## Dữ liệu nội dung

- 12 nhóm: màn hình, nguồn, nhiệt độ/hiệu năng, mạng, pin/sạc, âm thanh/micro, bàn phím/chuột, Bluetooth, lưu trữ, hệ điều hành, camera và máy in.
- 95 dấu hiệu quan sát và 52 kết luận/hướng kiểm tra, tổng cộng 147 mệnh đề.
- 64 luật Horn dạng kết hợp các điều kiện để suy ra một kết luận. Luật là hướng kiểm tra cần được chuyên gia thẩm định trước khi kết nối bộ suy diễn.
- 18 bài hướng dẫn, mỗi bài có ít nhất 4 bước, nhãn nền tảng, liên kết tài liệu chính thức và bài liên quan.
- 12 câu hỏi thường gặp.
- Tìm kiếm không dấu cho nhóm sự cố, bài viết, luật và mệnh đề; lọc theo nhóm và phân trang thư viện.

Các con số trên mô tả nội dung thật trong ứng dụng. Không thêm tài khoản, thiết bị hoặc lịch sử người dùng giả. Tập luật đã lưu được bổ sung một lần bằng migration có phiên bản; các lần tải trang tiếp theo không tự khôi phục luật đã xóa.

## Mở ứng dụng

Mở `SuyLuan.html` bằng Chrome hoặc Edge để dùng bản HTML độc lập. Mọi thay đổi giao diện đã được gộp vào tệp này. `review.html` cũng được cập nhật cùng nội dung để các liên kết cũ vẫn dùng được.

Hoặc chạy `start.bat`, rồi mở http://127.0.0.1:4173. Máy cần có Node.js. Dự án không có thư viện cần cài thêm.

```powershell
npm run dev
```

## Các phần đã triển khai

- Tổng quan: nhận diện SuyLuận, lối vào theo nhóm sự cố, cẩm nang và các hồ sơ gần đây.
- Kiểm tra thiết bị: bốn bước gồm thiết bị, nhóm vấn đề, dấu hiệu và xác nhận; tự lưu bản đang nhập.
- Thiết bị của tôi: thêm, sửa, xóa thông tin, chọn thiết bị để kiểm tra.
- Hồ sơ: lưu đúng dữ kiện Có/Không/Chưa rõ; xem lại và tải hồ sơ dạng văn bản.
- Lịch sử: tìm kiếm, lọc nhóm sự cố, ẩn và khôi phục hồ sơ.
- Cẩm nang: thư viện bài viết có tìm kiếm, lọc chủ đề, phân trang và câu hỏi thường gặp.
- Cài đặt: tên hiển thị, nghề nghiệp, thông tin lưu trữ và xuất JSON.
- Khu vực chuyên môn: quản lý mệnh đề, thêm/sửa/xóa và bật/tắt luật. Tách khỏi luồng kiểm tra dành cho người dùng.
- Thiết kế responsive, menu điện thoại, điều hướng bàn phím, hộp thoại và phản hồi sau thao tác.

## Phạm vi và dữ liệu

Đây là giai đoạn frontend theo yêu cầu. Chưa có backend, tài khoản, đồng bộ, thanh toán hoặc bộ suy diễn. Hồ sơ ghi nhận thông tin người dùng cung cấp và không tự khẳng định nguyên nhân. Trạng thái chưa có phân tích được hiển thị rõ tại hồ sơ; không dùng kết luận cố định giả làm kết quả.

Dữ liệu được lưu trong localStorage của trình duyệt với tiền tố `suyluan.product.`. Dữ liệu phiên bản 0.1 giữ nguyên ở khóa cũ. File HTML mở trực tiếp và địa chỉ localhost có vùng lưu trữ riêng. Xóa dữ liệu trình duyệt có thể làm mất thông tin; dùng chức năng xuất JSON để giữ một bản sao. Hồ sơ bị ẩn vẫn có thể khôi phục bằng bộ lọc “Hồ sơ đã ẩn”.

Không có dữ kiện khác với dữ kiện sai: Có là true, Không là false, Chưa rõ là null trong hồ sơ đã lưu. Không tự quy đổi Chưa rõ thành Không.

## Phát triển

```text
suy-luan-web/
  dist/
    index.html       Điểm vào của ứng dụng
    product.js       Màn hình, thao tác, quản lý trạng thái frontend
    product.css      Thiết kế sản phẩm và responsive
    data.js          Mệnh đề và tập luật nền tảng
    catalog.js       Nhóm sự cố, bài hướng dẫn, nguồn và FAQ
    favicon.svg      Nhận diện
  scripts/
    serve.mjs        Máy chủ tĩnh cục bộ, chỉ lắng nghe 127.0.0.1
    build-review.mjs Gộp HTML độc lập và kiểm tra cú pháp script
    validate-catalog.mjs Kiểm tra mã, liên kết tri thức và nội dung
  review.html        Bản mở trực tiếp
  start.bat          Khởi động trên Windows
```

Sau khi chỉnh mã nguồn:

```powershell
npm run check
npm run review
```

Font Be Vietnam Pro dùng Google Fonts khi có mạng, và Segoe UI/sans-serif dự phòng khi ngoại tuyến. Bản giao diện cũ được giữ trong `backups/`, không được tải bởi app và không thuộc nội dung triển khai.

## Giai đoạn tiếp theo

Kết nối API với bộ suy diễn tiến/lùi, lưu database và bổ sung giải thích nguyên nhân dựa trên luật. Trước khi kinh doanh thực tế cần hoàn thiện các phần này, xác thực người dùng nếu cần đồng bộ, kiểm thử tri thức và vận hành dịch vụ.

Repo lưu mã nguồn và bản HTML độc lập. Ứng dụng chạy cục bộ theo hướng dẫn trên; chưa triển khai website online hoặc kết nối backend.

