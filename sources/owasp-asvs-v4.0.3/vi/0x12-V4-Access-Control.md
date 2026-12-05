# V4 Kiểm soát truy cập

## Mục tiêu kiểm soát

Phân quyền là khái niệm chỉ cho phép những người được cấp quyền truy cập vào tài nguyên. Đảm bảo rằng một ứng dụng đã được xác minh đáp ứng các yêu cầu cấp cao sau:

* Những người truy cập tài nguyên có thông tin xác thực hợp lệ để làm điều đó.
* Người dùng được gắn với một tập vai trò và đặc quyền được xác định rõ ràng.
* Siêu dữ liệu về vai trò và quyền hạn được bảo vệ khỏi bị phát lại hoặc giả mạo.

## Yêu cầu xác minh bảo mật

## V4.1 Thiết kế kiểm soát truy cập chung

| # | Mô tả | L1 | L2 | L3 | CWE |
| :---: | :--- | :---: | :---:| :---: | :---: |
| **4.1.1** | Xác minh rằng ứng dụng thực thi các quy tắc kiểm soát truy cập trên một tầng dịch vụ đáng tin cậy, đặc biệt khi có kiểm soát truy cập phía máy khách mà có thể bị vượt qua. | ✓ | ✓ | ✓ | 602 |
| **4.1.2** | Xác minh rằng mọi thuộc tính của người dùng và dữ liệu cũng như thông tin chính sách được các kiểm soát truy cập sử dụng không thể bị người dùng cuối thao túng trừ khi được cho phép cụ thể. | ✓ | ✓ | ✓ | 639 |
| **4.1.3** | Xác minh rằng nguyên tắc đặc quyền tối thiểu được áp dụng - người dùng chỉ được truy cập các chức năng, tệp dữ liệu, URL, controller, dịch vụ và các tài nguyên khác mà họ có quyền cụ thể. Điều này bao hàm việc bảo vệ chống giả mạo và leo thang đặc quyền. ([C7](https://owasp.org/www-project-proactive-controls/#div-numbering)) | ✓ | ✓ | ✓ | 285 |
| **4.1.4** | [ĐÃ XÓA, TRÙNG VỚI 4.1.3] | | | | |
| **4.1.5** | Xác minh rằng các kiểm soát truy cập thất bại một cách an toàn, kể cả khi xảy ra ngoại lệ. ([C10](https://owasp.org/www-project-proactive-controls/#div-numbering)) | ✓ | ✓ | ✓ | 285 |

## V4.2 Kiểm soát truy cập cấp thao tác

| # | Mô tả | L1 | L2 | L3 | CWE |
| :---: | :--- | :---: | :---:| :---: | :---: |
| **4.2.1** | Xác minh rằng dữ liệu và API nhạy cảm được bảo vệ chống lại các cuộc tấn công Tham chiếu đối tượng trực tiếp không an toàn (IDOR) nhắm vào việc tạo, đọc, cập nhật và xóa bản ghi, chẳng hạn như tạo hoặc cập nhật bản ghi của người khác, xem bản ghi của tất cả mọi người, hoặc xóa toàn bộ bản ghi. | ✓ | ✓ | ✓ | 639 |
| **4.2.2** | Xác minh rằng ứng dụng hoặc framework thực thi cơ chế chống CSRF mạnh để bảo vệ các chức năng đã xác thực, và cơ chế chống tự động hóa hoặc chống CSRF hiệu quả bảo vệ các chức năng chưa xác thực. | ✓ | ✓ | ✓ | 352 |

## V4.3 Các lưu ý khác về kiểm soát truy cập

| # | Mô tả | L1 | L2 | L3 | CWE |
| :---: | :--- | :---: | :---:| :---: | :---: |
| **4.3.1** | Xác minh rằng các giao diện quản trị sử dụng xác thực đa yếu tố phù hợp để ngăn chặn việc sử dụng trái phép. | ✓ | ✓ | ✓ | 419 |
| **4.3.2** | Xác minh rằng tính năng duyệt thư mục bị vô hiệu hóa trừ khi chủ ý muốn bật. Ngoài ra, ứng dụng không được cho phép phát hiện hoặc làm lộ siêu dữ liệu của tệp hoặc thư mục, chẳng hạn Thumbs.db, .DS_Store, các thư mục .git hoặc .svn. | ✓ | ✓ | ✓ | 548 |
| **4.3.3** | Xác minh rằng ứng dụng có phân quyền bổ sung (chẳng hạn xác thực tăng cường hoặc xác thực thích ứng) cho các hệ thống có giá trị thấp hơn, và / hoặc phân tách nhiệm vụ cho các ứng dụng có giá trị cao để thực thi các kiểm soát chống gian lận phù hợp với rủi ro của ứng dụng và các vụ gian lận trước đây. | | ✓ | ✓ | 732 |

## Tài liệu tham khảo

Để biết thêm thông tin, xem thêm:

* [OWASP Testing Guide 4.0: Authorization](https://owasp.org/www-project-web-security-testing-guide/v41/4-Web_Application_Security_Testing/05-Authorization_Testing/README.html)
* [OWASP Cheat Sheet: Access Control](https://cheatsheetseries.owasp.org/cheatsheets/Access_Control_Cheat_Sheet.html)
* [OWASP CSRF Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Cross-Site_Request_Forgery_Prevention_Cheat_Sheet.html)
* [OWASP REST Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/REST_Security_Cheat_Sheet.html)
