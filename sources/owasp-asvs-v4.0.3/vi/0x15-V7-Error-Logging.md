# V7 Xử lý lỗi và Ghi nhật ký

## Mục tiêu kiểm soát

Mục tiêu chính của xử lý lỗi và ghi nhật ký là cung cấp thông tin hữu ích cho người dùng, quản trị viên và các đội ứng phó sự cố. Mục tiêu không phải là tạo ra lượng nhật ký khổng lồ, mà là nhật ký chất lượng cao, với nhiều tín hiệu hơn là nhiễu bị loại bỏ.

Nhật ký chất lượng cao thường chứa dữ liệu nhạy cảm, và phải được bảo vệ theo các luật hoặc chỉ thị về quyền riêng tư dữ liệu của địa phương. Điều này nên bao gồm:

* Không thu thập hoặc ghi nhật ký thông tin nhạy cảm trừ khi có yêu cầu cụ thể.
* Bảo đảm mọi thông tin được ghi nhật ký được xử lý an toàn và được bảo vệ theo phân loại dữ liệu của nó.
* Bảo đảm nhật ký không được lưu trữ vĩnh viễn, mà có thời hạn tồn tại tuyệt đối càng ngắn càng tốt.

Nếu nhật ký chứa dữ liệu riêng tư hoặc nhạy cảm, mà định nghĩa của chúng khác nhau giữa các quốc gia, thì nhật ký trở thành một trong những thông tin nhạy cảm nhất mà ứng dụng nắm giữ và do đó tự bản thân rất hấp dẫn đối với kẻ tấn công.

Cũng quan trọng là bảo đảm ứng dụng thất bại một cách an toàn và các lỗi không tiết lộ thông tin không cần thiết.

## V7.1 Nội dung nhật ký

Ghi nhật ký thông tin nhạy cảm là nguy hiểm - bản thân nhật ký trở thành thông tin được phân loại, nghĩa là chúng cần được mã hóa, chịu các chính sách lưu giữ, và phải được tiết lộ trong các cuộc kiểm toán bảo mật. Hãy bảo đảm chỉ lưu thông tin cần thiết trong nhật ký, và chắc chắn không có thông tin thanh toán, thông tin xác thực (bao gồm session token), thông tin nhạy cảm hoặc thông tin nhận dạng cá nhân.

V7.1 bao quát OWASP Top 10 2017:A10. Vì 2017:A10 và phần này không thể kiểm thử xâm nhập, điều quan trọng là:

* Lập trình viên phải bảo đảm tuân thủ đầy đủ phần này, như thể tất cả các hạng mục đều được đánh dấu L1
* Người kiểm thử xâm nhập phải xác nhận việc tuân thủ đầy đủ tất cả các hạng mục trong V7.1 thông qua phỏng vấn, ảnh chụp màn hình hoặc xác nhận bằng lời

| # | Mô tả | L1 | L2 | L3 | CWE |
| :---: | :--- | :---: | :---:| :---: | :---: |
| **7.1.1** | Xác minh rằng ứng dụng không ghi nhật ký thông tin xác thực hoặc chi tiết thanh toán. Session token chỉ nên được lưu trong nhật ký ở dạng băm không thể đảo ngược. ([C9, C10](https://owasp.org/www-project-proactive-controls/#div-numbering)) | ✓ | ✓ | ✓ | 532 |
| **7.1.2** | Xác minh rằng ứng dụng không ghi nhật ký các dữ liệu nhạy cảm khác được định nghĩa theo luật quyền riêng tư của địa phương hoặc chính sách bảo mật liên quan. ([C9](https://owasp.org/www-project-proactive-controls/#div-numbering)) | ✓ | ✓ | ✓ | 532 |
| **7.1.3** | Xác minh rằng ứng dụng ghi nhật ký các sự kiện liên quan đến bảo mật, bao gồm các sự kiện xác thực thành công và thất bại, các lỗi kiểm soát truy cập, các lỗi deserialization và các lỗi xác thực đầu vào. ([C5, C7](https://owasp.org/www-project-proactive-controls/#div-numbering)) | | ✓ | ✓ | 778 |
| **7.1.4** | Xác minh rằng mỗi sự kiện nhật ký bao gồm thông tin cần thiết cho phép điều tra chi tiết dòng thời gian khi một sự kiện xảy ra. ([C9](https://owasp.org/www-project-proactive-controls/#div-numbering)) | | ✓ | ✓ | 778 |

## V7.2 Xử lý nhật ký

Việc ghi nhật ký kịp thời là then chốt đối với các sự kiện kiểm toán, phân loại (triage) và leo thang. Bảo đảm nhật ký của ứng dụng rõ ràng và có thể dễ dàng được giám sát và phân tích, tại chỗ hoặc được chuyển (ship) đến một hệ thống giám sát từ xa.

V7.2 bao quát OWASP Top 10 2017:A10. Vì 2017:A10 và phần này không thể kiểm thử xâm nhập, điều quan trọng là:

* Lập trình viên phải bảo đảm tuân thủ đầy đủ phần này, như thể tất cả các hạng mục đều được đánh dấu L1
* Người kiểm thử xâm nhập phải xác nhận việc tuân thủ đầy đủ tất cả các hạng mục trong V7.2 thông qua phỏng vấn, ảnh chụp màn hình hoặc xác nhận bằng lời

| # | Mô tả | L1 | L2 | L3 | CWE |
| :---: | :--- | :---: | :---:| :---: | :---: |
| **7.2.1** | Xác minh rằng mọi quyết định xác thực đều được ghi nhật ký, mà không lưu session token hoặc mật khẩu nhạy cảm. Điều này nên bao gồm các yêu cầu cùng siêu dữ liệu liên quan cần cho các cuộc điều tra bảo mật. | | ✓ | ✓ | 778 |
| **7.2.2** | Xác minh rằng mọi quyết định kiểm soát truy cập có thể được ghi nhật ký và mọi quyết định thất bại đều được ghi nhật ký. Điều này nên bao gồm các yêu cầu cùng siêu dữ liệu liên quan cần cho các cuộc điều tra bảo mật. | | ✓ | ✓ | 285 |

## V7.3 Bảo vệ nhật ký

Nhật ký có thể bị sửa đổi hoặc xóa một cách dễ dàng thì vô dụng đối với điều tra và truy tố. Việc tiết lộ nhật ký có thể làm lộ các chi tiết bên trong của ứng dụng hoặc dữ liệu mà nó chứa. Phải cẩn trọng khi bảo vệ nhật ký khỏi việc bị tiết lộ, sửa đổi hoặc xóa trái phép.

| # | Mô tả | L1 | L2 | L3 | CWE |
| :---: | :--- | :---: | :---:| :---: | :---: |
| **7.3.1** | Xác minh rằng tất cả các thành phần ghi nhật ký mã hóa dữ liệu phù hợp để ngăn log injection. ([C9](https://owasp.org/www-project-proactive-controls/#div-numbering)) | | ✓ | ✓ | 117 |
| **7.3.2** | [ĐÃ XÓA, TRÙNG VỚI 7.3.1] | | | | |
| **7.3.3** | Xác minh rằng nhật ký bảo mật được bảo vệ khỏi truy cập và sửa đổi trái phép. ([C9](https://owasp.org/www-project-proactive-controls/#div-numbering)) | | ✓ | ✓ | 200 |
| **7.3.4** | Xác minh rằng các nguồn thời gian được đồng bộ về đúng thời gian và múi giờ. Hãy cân nhắc nghiêm túc việc chỉ ghi nhật ký theo UTC nếu các hệ thống mang tính toàn cầu để hỗ trợ phân tích pháp y sau sự cố. ([C9](https://owasp.org/www-project-proactive-controls/#div-numbering)) | | ✓ | ✓ | |

Lưu ý: Mã hóa nhật ký (7.3.1) khó kiểm thử và rà soát bằng các công cụ động tự động và kiểm thử xâm nhập, nhưng kiến trúc sư, lập trình viên và người rà soát mã nguồn nên coi đây là yêu cầu L1.

## V7.4 Xử lý lỗi

Mục đích của xử lý lỗi là cho phép ứng dụng cung cấp các sự kiện liên quan đến bảo mật để giám sát, phân loại (triage) và leo thang. Mục đích không phải là tạo ra nhật ký. Khi ghi nhật ký các sự kiện liên quan đến bảo mật, hãy bảo đảm nhật ký có mục đích, và có thể được SIEM hoặc phần mềm phân tích phân biệt.

| # | Mô tả | L1 | L2 | L3 | CWE |
| :---: | :--- | :---: | :---:| :---: | :---: |
| **7.4.1** | Xác minh rằng một thông báo chung chung được hiển thị khi xảy ra lỗi bất ngờ hoặc lỗi nhạy cảm về bảo mật, có thể kèm một ID duy nhất mà nhân viên hỗ trợ có thể dùng để điều tra. ([C10](https://owasp.org/www-project-proactive-controls/#div-numbering)) | ✓ | ✓ | ✓ | 210 |
| **7.4.2** | Xác minh rằng xử lý ngoại lệ (hoặc cơ chế tương đương về chức năng) được sử dụng xuyên suốt codebase để xử lý các điều kiện lỗi dự kiến và bất ngờ. ([C10](https://owasp.org/www-project-proactive-controls/#div-numbering)) | | ✓ | ✓ | 544 |
| **7.4.3** | Xác minh rằng một trình xử lý lỗi "phương án cuối cùng" được định nghĩa để bắt tất cả các ngoại lệ không được xử lý. ([C10](https://owasp.org/www-project-proactive-controls/#div-numbering)) | | ✓ | ✓ | 431 |

Lưu ý: Một số ngôn ngữ, chẳng hạn Swift và Go - và qua thực hành thiết kế phổ biến - nhiều ngôn ngữ hàm, không hỗ trợ ngoại lệ hoặc trình xử lý sự kiện phương án cuối cùng. Trong trường hợp này, kiến trúc sư và lập trình viên nên sử dụng một mẫu, ngôn ngữ hoặc framework phù hợp để bảo đảm ứng dụng có thể xử lý an toàn các sự kiện ngoại lệ, bất ngờ hoặc liên quan đến bảo mật.

## Tài liệu tham khảo

Để biết thêm thông tin, xem thêm:

* [OWASP Testing Guide 4.0 content: Testing for Error Handling](https://owasp.org/www-project-web-security-testing-guide/v41/4-Web_Application_Security_Testing/08-Testing_for_Error_Handling/README.html)
* [OWASP Authentication Cheat Sheet section about error messages](https://cheatsheetseries.owasp.org/cheatsheets/Authentication_Cheat_Sheet.html#authentication-and-error-messages)
