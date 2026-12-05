# V11 Logic nghiệp vụ

## Mục tiêu kiểm soát

Bảo đảm rằng một ứng dụng được xác minh đáp ứng các yêu cầu cấp cao sau:

* Luồng logic nghiệp vụ diễn ra tuần tự, được xử lý theo thứ tự, và không thể bị vượt qua.
* Logic nghiệp vụ bao gồm các giới hạn để phát hiện và ngăn chặn các cuộc tấn công tự động, chẳng hạn các khoản chuyển tiền nhỏ liên tục, hoặc thêm một triệu người bạn từng người một, v.v.
* Các luồng logic nghiệp vụ có giá trị cao đã xem xét các tình huống lạm dụng và các tác nhân độc hại, và có biện pháp bảo vệ chống các cuộc tấn công giả mạo (spoofing), can thiệp (tampering), tiết lộ thông tin và nâng cao đặc quyền.

## V11.1 Bảo mật logic nghiệp vụ

Bảo mật logic nghiệp vụ mang tính đặc thù đối với từng ứng dụng đến mức không có danh sách kiểm tra nào có thể áp dụng chung. Bảo mật logic nghiệp vụ phải được thiết kế ngay từ đầu để chống lại các mối đe dọa bên ngoài có khả năng xảy ra - không thể bổ sung bằng tường lửa ứng dụng web hoặc truyền thông an toàn. Chúng tôi khuyến nghị sử dụng mô hình hóa mối đe dọa trong các sprint thiết kế, chẳng hạn dùng OWASP Cornucopia hoặc các công cụ tương tự.

| # | Mô tả | L1 | L2 | L3 | CWE |
| :---: | :--- | :---: | :---:| :---: | :---: |
| **11.1.1** | Xác minh ứng dụng chỉ xử lý các luồng logic nghiệp vụ của cùng một người dùng theo đúng thứ tự các bước tuần tự và không bỏ qua bước nào.| ✓ | ✓ | ✓ | 841 |
| **11.1.2** | Xác minh ứng dụng chỉ xử lý các luồng logic nghiệp vụ mà mọi bước được xử lý trong khoảng thời gian thực tế của con người, nghĩa là các giao dịch không được gửi quá nhanh.| ✓ | ✓ | ✓ | 799 |
| **11.1.3** | Xác minh ứng dụng có các giới hạn phù hợp cho các hành động hoặc giao dịch nghiệp vụ cụ thể và được thực thi đúng trên cơ sở từng người dùng. | ✓ | ✓ | ✓ | 770 |
| **11.1.4** | Xác minh ứng dụng có các biện pháp kiểm soát chống tự động hóa (anti-automation) để bảo vệ chống các lệnh gọi quá mức, chẳng hạn rút trích dữ liệu hàng loạt, các yêu cầu logic nghiệp vụ, tải tệp lên, hoặc các cuộc tấn công từ chối dịch vụ. | ✓ | ✓ | ✓ | 770 |
| **11.1.5** | Xác minh ứng dụng có các giới hạn hoặc cơ chế kiểm tra hợp lệ về logic nghiệp vụ để bảo vệ chống các rủi ro hoặc mối đe dọa nghiệp vụ có khả năng xảy ra, được xác định bằng mô hình hóa mối đe dọa hoặc các phương pháp tương tự. | ✓ | ✓ | ✓ | 841 |
| **11.1.6** | Xác minh ứng dụng không gặp các vấn đề "Time Of Check to Time Of Use" (TOCTOU) hoặc các điều kiện chạy đua (race condition) khác đối với các thao tác nhạy cảm. | | ✓ | ✓ | 367 |
| **11.1.7** | Xác minh ứng dụng giám sát các sự kiện hoặc hoạt động bất thường từ góc độ logic nghiệp vụ. Ví dụ, các nỗ lực thực hiện hành động sai thứ tự hoặc các hành động mà người dùng bình thường sẽ không bao giờ thử. ([C9](https://owasp.org/www-project-proactive-controls/#div-numbering)) | | ✓ | ✓ | 754 |
| **11.1.8** | Xác minh ứng dụng có cảnh báo có thể cấu hình khi phát hiện các cuộc tấn công tự động hoặc hoạt động bất thường. | | ✓ | ✓ | 390 |

## Tài liệu tham khảo

Để biết thêm thông tin, xem thêm:

* [OWASP Web Security Testing Guide 4.1: Business Logic Testing](https://owasp.org/www-project-web-security-testing-guide/v41/4-Web_Application_Security_Testing/10-Business_Logic_Testing/README.html)
* Chống tự động hóa có thể đạt được theo nhiều cách, bao gồm việc sử dụng [OWASP AppSensor](https://github.com/jtmelton/appsensor) và [OWASP Automated Threats to Web Applications](https://owasp.org/www-project-automated-threats-to-web-applications/)
* [OWASP AppSensor](https://github.com/jtmelton/appsensor) cũng có thể hỗ trợ Phát hiện và Phản ứng với tấn công.
* [OWASP Cornucopia](https://owasp.org/www-project-cornucopia/)
