# V9 Truyền thông

## Mục tiêu kiểm soát

Bảo đảm rằng một ứng dụng được xác minh đáp ứng các yêu cầu cấp cao sau:

* Yêu cầu TLS hoặc mã hóa mạnh, bất kể mức độ nhạy cảm của nội dung.
* Tuân theo hướng dẫn mới nhất, bao gồm:
  * Lời khuyên về cấu hình
  * Các thuật toán và bộ mã hóa (cipher) được ưu tiên
* Tránh các thuật toán và cipher yếu hoặc sắp bị loại bỏ, trừ khi là phương án cuối cùng
* Vô hiệu hóa các thuật toán và cipher đã lỗi thời hoặc đã biết là không an toàn.

Trong phạm vi các yêu cầu này:

* Luôn cập nhật theo lời khuyên khuyến nghị của ngành về cấu hình TLS an toàn, vì lời khuyên này thay đổi thường xuyên (thường do các thuật toán và cipher hiện có bị phá vỡ nghiêm trọng).
* Sử dụng phiên bản mới nhất của các công cụ rà soát cấu hình TLS để thiết lập thứ tự ưu tiên và lựa chọn thuật toán.
* Kiểm tra cấu hình định kỳ để bảo đảm truyền thông an toàn luôn hiện diện và có hiệu lực.

## V9.1 Bảo mật truyền thông với máy khách

Bảo đảm mọi thông điệp của máy khách được gửi qua mạng được mã hóa, sử dụng TLS 1.2 trở lên.
Sử dụng các công cụ cập nhật để rà soát cấu hình phía máy khách một cách thường xuyên.

| # | Mô tả | L1 | L2 | L3 | CWE |
| :---: | :--- | :---: | :---:| :---: | :---: |
| **9.1.1** | Xác minh TLS được sử dụng cho mọi kết nối của máy khách, và không quay lui (fall back) về truyền thông không an toàn hoặc không mã hóa. ([C8](https://owasp.org/www-project-proactive-controls/#div-numbering)) | ✓ | ✓ | ✓ | 319 |
| **9.1.2** | Xác minh, bằng các công cụ kiểm thử TLS cập nhật, rằng chỉ các bộ mã hóa (cipher suite) mạnh được bật, và các cipher suite mạnh nhất được đặt ưu tiên. | ✓ | ✓ | ✓ | 326 |
| **9.1.3** | Xác minh chỉ các phiên bản giao thức TLS mới nhất được khuyến nghị được bật, chẳng hạn TLS 1.2 và TLS 1.3. Phiên bản mới nhất của giao thức TLS nên là lựa chọn ưu tiên. | ✓ | ✓ | ✓ | 326 |

## V9.2 Bảo mật truyền thông của máy chủ

Truyền thông của máy chủ không chỉ là HTTP. Các kết nối an toàn đến và đi từ các hệ thống khác, chẳng hạn hệ thống giám sát, công cụ quản trị, truy cập từ xa và ssh, middleware, cơ sở dữ liệu, mainframe, hệ thống đối tác hoặc nguồn bên ngoài &mdash; phải được thiết lập. Tất cả các kết nối này phải được mã hóa để ngăn tình trạng "cứng ở bên ngoài, nhưng bên trong lại dễ bị chặn bắt một cách tầm thường".

| # | Mô tả | L1 | L2 | L3 | CWE |
| :---: | :--- | :---: | :---:| :---: | :---: |
| **9.2.1** | Xác minh các kết nối đến và đi từ máy chủ sử dụng chứng chỉ TLS tin cậy. Khi dùng chứng chỉ do nội bộ tạo ra hoặc tự ký, máy chủ phải được cấu hình chỉ tin cậy các CA nội bộ cụ thể và các chứng chỉ tự ký cụ thể. Tất cả các chứng chỉ khác phải bị từ chối. | | ✓ | ✓ | 295 |
| **9.2.2** | Xác minh truyền thông được mã hóa, chẳng hạn TLS, được sử dụng cho mọi kết nối đến và đi, bao gồm cổng quản trị, giám sát, xác thực, lệnh gọi API hoặc web service, cơ sở dữ liệu, đám mây, serverless, mainframe, và các kết nối bên ngoài và đối tác. Máy chủ không được quay lui về các giao thức không an toàn hoặc không mã hóa. | | ✓ | ✓ | 319 |
| **9.2.3** | Xác minh mọi kết nối được mã hóa đến các hệ thống bên ngoài có liên quan đến thông tin hoặc chức năng nhạy cảm đều được xác thực. | | ✓ | ✓ | 287 |
| **9.2.4** | Xác minh việc thu hồi chứng chỉ phù hợp, chẳng hạn OCSP Stapling (Online Certificate Status Protocol), được bật và cấu hình. | | ✓ | ✓ | 299 |
| **9.2.5** | Xác minh các lỗi kết nối TLS phía backend được ghi nhật ký. | | | ✓ | 544 |

## Tài liệu tham khảo

Để biết thêm thông tin, xem thêm:

* [OWASP – TLS Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Transport_Layer_Protection_Cheat_Sheet.html)
* [OWASP - Pinning Guide](https://owasp.org/www-community/controls/Certificate_and_Public_Key_Pinning)
* Ghi chú về "Các chế độ TLS được phê duyệt":
    * Trước đây, ASVS tham chiếu đến tiêu chuẩn FIPS 140-2 của Hoa Kỳ, nhưng với một tiêu chuẩn toàn cầu, việc áp dụng các tiêu chuẩn của Hoa Kỳ có thể khó khăn, mâu thuẫn hoặc gây nhầm lẫn.
    * Một cách tốt hơn để đạt được sự tuân thủ mục 9.1 là xem xét các hướng dẫn như [Mozilla's Server Side TLS](https://wiki.mozilla.org/Security/Server_Side_TLS) hoặc [generate known good configurations](https://mozilla.github.io/server-side-tls/ssl-config-generator/), và sử dụng các công cụ đánh giá TLS đã biết và cập nhật để đạt được mức bảo mật mong muốn.
