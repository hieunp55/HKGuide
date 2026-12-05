# V8 Bảo vệ dữ liệu

## Mục tiêu kiểm soát

Bảo vệ dữ liệu hợp lý dựa trên ba yếu tố then chốt: Tính bí mật (Confidentiality), Tính toàn vẹn (Integrity) và Tính sẵn sàng (Availability), gọi tắt là CIA. Tiêu chuẩn này giả định rằng việc bảo vệ dữ liệu được thực thi trên một hệ thống tin cậy, chẳng hạn máy chủ, đã được củng cố (hardening) và có đủ các biện pháp bảo vệ.

Ứng dụng phải giả định rằng mọi thiết bị của người dùng đều đã bị xâm phạm theo một cách nào đó. Khi ứng dụng truyền hoặc lưu trữ thông tin nhạy cảm trên các thiết bị không an toàn, chẳng hạn máy tính dùng chung, điện thoại và máy tính bảng, ứng dụng có trách nhiệm bảo đảm dữ liệu lưu trên các thiết bị đó được mã hóa và không thể bị lấy, thay đổi hoặc tiết lộ trái phép một cách dễ dàng.

Bảo đảm rằng một ứng dụng được xác minh đáp ứng các yêu cầu bảo vệ dữ liệu cấp cao sau:

* Tính bí mật: Dữ liệu phải được bảo vệ khỏi việc bị quan sát hoặc tiết lộ trái phép, cả khi truyền tải và khi lưu trữ.
* Tính toàn vẹn: Dữ liệu phải được bảo vệ khỏi việc bị kẻ tấn công trái phép tạo, thay đổi hoặc xóa với mục đích xấu.
* Tính sẵn sàng: Dữ liệu phải sẵn sàng cho người dùng được ủy quyền khi cần.

## V8.1 Bảo vệ dữ liệu chung

| # | Mô tả | L1 | L2 | L3 | CWE |
| :---: | :--- | :---: | :---:| :---: | :---: |
| **8.1.1** | Xác minh ứng dụng bảo vệ dữ liệu nhạy cảm không bị lưu đệm (cache) trong các thành phần phía máy chủ như bộ cân bằng tải và bộ nhớ đệm của ứng dụng. | | ✓ | ✓ | 524 |
| **8.1.2** | Xác minh mọi bản sao được lưu đệm hoặc tạm thời của dữ liệu nhạy cảm lưu trên máy chủ đều được bảo vệ khỏi truy cập trái phép hoặc được xóa/vô hiệu hóa sau khi người dùng được ủy quyền đã truy cập dữ liệu nhạy cảm đó. | | ✓ | ✓ | 524 |
| **8.1.3** | Xác minh ứng dụng giảm thiểu số lượng tham số trong một yêu cầu, chẳng hạn trường ẩn, biến Ajax, cookie và giá trị header. | | ✓ | ✓ | 233 |
| **8.1.4** | Xác minh ứng dụng có thể phát hiện và cảnh báo về số lượng yêu cầu bất thường, chẳng hạn theo IP, theo người dùng, tổng số mỗi giờ hoặc mỗi ngày, hoặc bất kỳ tiêu chí nào phù hợp với ứng dụng. | | ✓ | ✓ | 770 |
| **8.1.5** | Xác minh việc sao lưu định kỳ dữ liệu quan trọng được thực hiện và việc khôi phục dữ liệu thử nghiệm được tiến hành. | | | ✓ | 19 |
| **8.1.6** | Xác minh các bản sao lưu được lưu trữ an toàn để ngăn dữ liệu bị đánh cắp hoặc bị hỏng. | | | ✓ | 19 |

## V8.2 Bảo vệ dữ liệu phía máy khách

| # | Mô tả | L1 | L2 | L3 | CWE |
| :---: | :--- | :---: | :---:| :---: | :---: |
| **8.2.1** | Xác minh ứng dụng thiết lập đủ các header chống lưu đệm (anti-caching) để dữ liệu nhạy cảm không bị lưu đệm trong các trình duyệt hiện đại. | ✓ | ✓ | ✓ | 525 |
| **8.2.2** | Xác minh dữ liệu lưu trong bộ nhớ trình duyệt (chẳng hạn localStorage, sessionStorage, IndexedDB hoặc cookie) không chứa dữ liệu nhạy cảm. | ✓ | ✓ | ✓ | 922 |
| **8.2.3** | Xác minh dữ liệu đã xác thực được xóa khỏi bộ nhớ phía máy khách, chẳng hạn DOM của trình duyệt, sau khi máy khách hoặc phiên kết thúc. | ✓ | ✓ | ✓ | 922 |

## V8.3 Dữ liệu riêng tư nhạy cảm

Phần này giúp bảo vệ dữ liệu nhạy cảm khỏi việc bị tạo, đọc, cập nhật hoặc xóa mà không được phép, đặc biệt với số lượng lớn.

Việc tuân thủ phần này kéo theo việc tuân thủ V4 Kiểm soát truy cập, và đặc biệt là V4.2. Ví dụ, để bảo vệ chống cập nhật hoặc tiết lộ trái phép thông tin cá nhân nhạy cảm, cần tuân thủ V4.2.1. Hãy tuân thủ cả phần này và V4 để có phạm vi bao phủ đầy đủ.

Lưu ý: Các quy định và luật về quyền riêng tư, chẳng hạn Các nguyên tắc về quyền riêng tư của Úc APP-11 hoặc GDPR, ảnh hưởng trực tiếp đến cách ứng dụng phải triển khai việc lưu trữ, sử dụng và truyền thông tin cá nhân nhạy cảm. Mức độ ảnh hưởng trải rộng từ các hình phạt nghiêm khắc đến những lời khuyên đơn giản. Hãy tham khảo luật và quy định tại địa phương của bạn, đồng thời tham vấn chuyên gia về quyền riêng tư hoặc luật sư có chuyên môn khi cần.

| # | Mô tả | L1 | L2 | L3 | CWE |
| :---: | :--- | :---: | :---:| :---: | :---: |
| **8.3.1** | Xác minh dữ liệu nhạy cảm được gửi đến máy chủ trong phần thân (body) hoặc header của thông điệp HTTP, và các tham số query string của bất kỳ phương thức HTTP nào đều không chứa dữ liệu nhạy cảm. | ✓ | ✓ | ✓ | 319 |
| **8.3.2** | Xác minh người dùng có phương thức để xóa hoặc xuất dữ liệu của mình theo yêu cầu. | ✓ | ✓ | ✓ | 212 |
| **8.3.3** | Xác minh người dùng được cung cấp ngôn ngữ rõ ràng về việc thu thập và sử dụng thông tin cá nhân do họ cung cấp, và người dùng đã đồng ý chủ động (opt-in) cho việc sử dụng dữ liệu đó trước khi dữ liệu được sử dụng theo bất kỳ cách nào. | ✓ | ✓ | ✓ | 285 |
| **8.3.4** | Xác minh mọi dữ liệu nhạy cảm do ứng dụng tạo ra và xử lý đã được xác định, và bảo đảm có chính sách về cách xử lý dữ liệu nhạy cảm. ([C8](https://owasp.org/www-project-proactive-controls/#div-numbering)) | ✓ | ✓ | ✓ | 200 |
| **8.3.5** | Xác minh việc truy cập dữ liệu nhạy cảm được kiểm toán (không ghi nhật ký chính dữ liệu nhạy cảm đó), nếu dữ liệu được thu thập theo các chỉ thị bảo vệ dữ liệu liên quan hoặc khi yêu cầu ghi nhật ký truy cập. | | ✓ | ✓ | 532 |
| **8.3.6** | Xác minh thông tin nhạy cảm trong bộ nhớ được ghi đè ngay khi không còn cần thiết, bằng số không hoặc dữ liệu ngẫu nhiên, nhằm giảm thiểu các cuộc tấn công trích xuất bộ nhớ (memory dumping). | | ✓ | ✓ | 226 |
| **8.3.7** | Xác minh thông tin nhạy cảm hoặc riêng tư bắt buộc phải mã hóa được mã hóa bằng các thuật toán đã được phê duyệt, đảm bảo cả tính bí mật và tính toàn vẹn. ([C8](https://owasp.org/www-project-proactive-controls/#div-numbering)) | | ✓ | ✓ | 327 |
| **8.3.8** | Xác minh thông tin cá nhân nhạy cảm chịu sự phân loại lưu giữ dữ liệu, sao cho dữ liệu cũ hoặc lỗi thời được xóa tự động, theo lịch trình, hoặc khi tình huống yêu cầu. | | ✓ | ✓ | 285 |

Khi xem xét việc bảo vệ dữ liệu, một cân nhắc chính nên xoay quanh việc trích xuất hoặc sửa đổi hàng loạt, hoặc sử dụng quá mức. Ví dụ, nhiều hệ thống mạng xã hội chỉ cho phép người dùng thêm 100 người bạn mới mỗi ngày, nhưng các yêu cầu đó đến từ hệ thống nào thì không quan trọng. Một nền tảng ngân hàng có thể muốn chặn hơn 5 giao dịch mỗi giờ chuyển hơn 1000 euro đến các tổ chức bên ngoài. Yêu cầu của mỗi hệ thống có khả năng rất khác nhau, do đó việc quyết định thế nào là "bất thường" phải xét đến mô hình mối đe dọa và rủi ro nghiệp vụ. Các tiêu chí quan trọng là khả năng phát hiện, ngăn chặn, hoặc tốt hơn là chặn đứng các hành động hàng loạt bất thường như vậy.

## Tài liệu tham khảo

Để biết thêm thông tin, xem thêm:

* [Consider using Security Headers website to check security and anti-caching headers](https://securityheaders.io)
* [OWASP Secure Headers project](https://owasp.org/www-project-secure-headers/)
* [OWASP Privacy Risks Project](https://owasp.org/www-project-top-10-privacy-risks/)
* [OWASP User Privacy Protection Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/User_Privacy_Protection_Cheat_Sheet.html)
* [European Union General Data Protection Regulation (GDPR) overview](https://edps.europa.eu/data-protection_en)
* [European Union Data Protection Supervisor - Internet Privacy Engineering Network](https://edps.europa.eu/data-protection/ipen-internet-privacy-engineering-network_en)
