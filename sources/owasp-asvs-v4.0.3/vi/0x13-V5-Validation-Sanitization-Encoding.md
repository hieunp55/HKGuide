# V5 Xác thực đầu vào, Làm sạch và Mã hóa đầu ra

## Mục tiêu kiểm soát

Điểm yếu bảo mật phổ biến nhất của ứng dụng web là không xác thực đúng đầu vào đến từ máy khách hoặc môi trường trước khi sử dụng trực tiếp mà không mã hóa đầu ra. Điểm yếu này dẫn đến hầu hết các lỗ hổng nghiêm trọng trong ứng dụng web, chẳng hạn Cross-Site Scripting (XSS), SQL injection, interpreter injection, tấn công locale/Unicode, tấn công hệ thống tệp và tràn bộ đệm.

Đảm bảo rằng một ứng dụng đã được xác minh đáp ứng các yêu cầu cấp cao sau:

* Kiến trúc xác thực đầu vào và mã hóa đầu ra có một quy trình (pipeline) được thống nhất để ngăn chặn các cuộc tấn công injection.
* Dữ liệu đầu vào được định kiểu chặt chẽ, được xác thực, được kiểm tra phạm vi hoặc độ dài, hoặc trong trường hợp xấu nhất là được làm sạch hoặc lọc.
* Dữ liệu đầu ra được mã hóa hoặc thoát (escape) theo ngữ cảnh của dữ liệu, càng gần trình thông dịch càng tốt.

Với kiến trúc ứng dụng web hiện đại, mã hóa đầu ra quan trọng hơn bao giờ hết. Trong một số tình huống, rất khó cung cấp xác thực đầu vào vững chắc, vì vậy việc sử dụng các API an toàn hơn như truy vấn tham số hóa, framework template tự động thoát, hoặc mã hóa đầu ra được lựa chọn cẩn thận là then chốt đối với bảo mật của ứng dụng.

## V5.1 Xác thực đầu vào

Các biện pháp kiểm soát xác thực đầu vào được triển khai đúng cách, sử dụng danh sách cho phép (allow list) mang tính khẳng định và định kiểu dữ liệu chặt chẽ, có thể loại bỏ hơn 90% các cuộc tấn công injection. Kiểm tra độ dài và phạm vi có thể giảm thêm. Việc xây dựng sẵn xác thực đầu vào an toàn là bắt buộc trong giai đoạn kiến trúc ứng dụng, các sprint thiết kế, lập trình, và kiểm thử đơn vị và tích hợp. Mặc dù nhiều hạng mục trong số này không thể được tìm thấy trong kiểm thử xâm nhập, hậu quả của việc không triển khai chúng thường được tìm thấy trong V5.3 - Các yêu cầu về Mã hóa đầu ra và Ngăn chặn Injection. Lập trình viên và người rà soát mã an toàn được khuyến nghị coi phần này như thể L1 là bắt buộc đối với tất cả các hạng mục để ngăn chặn injection.

| # | Mô tả | L1 | L2 | L3 | CWE |
| :---: | :--- | :---: | :---:| :---: | :---: |
| **5.1.1** | Xác minh rằng ứng dụng có biện pháp phòng thủ chống lại các cuộc tấn công HTTP parameter pollution, đặc biệt nếu framework của ứng dụng không phân biệt nguồn của các tham số yêu cầu (GET, POST, cookie, header hoặc biến môi trường). | ✓ | ✓ | ✓ | 235 |
| **5.1.2** | Xác minh rằng các framework bảo vệ chống lại các cuộc tấn công gán tham số hàng loạt (mass parameter assignment), hoặc ứng dụng có biện pháp đối phó để bảo vệ chống lại việc gán tham số không an toàn, chẳng hạn đánh dấu các trường là private hoặc tương tự. ([C5](https://owasp.org/www-project-proactive-controls/#div-numbering)) | ✓ | ✓ | ✓ | 915 |
| **5.1.3** | Xác minh rằng mọi đầu vào (trường biểu mẫu HTML, yêu cầu REST, tham số URL, HTTP header, cookie, tệp batch, nguồn cấp RSS, v.v.) được xác thực bằng xác thực khẳng định (danh sách cho phép). ([C5](https://owasp.org/www-project-proactive-controls/#div-numbering)) | ✓ | ✓ | ✓ | 20 |
| **5.1.4** | Xác minh rằng dữ liệu có cấu trúc được định kiểu chặt chẽ và được xác thực theo một lược đồ đã định nghĩa, bao gồm ký tự cho phép, độ dài và mẫu (ví dụ số thẻ tín dụng, địa chỉ e-mail, số điện thoại, hoặc xác thực rằng hai trường liên quan là hợp lý, chẳng hạn kiểm tra quận/huyện và mã bưu chính khớp nhau). ([C5](https://owasp.org/www-project-proactive-controls/#div-numbering)) | ✓ | ✓ | ✓ | 20 |
| **5.1.5** | Xác minh rằng việc chuyển hướng (redirect) và chuyển tiếp (forward) URL chỉ cho phép các đích nằm trong danh sách cho phép, hoặc hiển thị cảnh báo khi chuyển hướng đến nội dung có thể không đáng tin cậy. | ✓ | ✓ | ✓ | 601 |

## V5.2 Làm sạch và Sandbox

| # | Mô tả | L1 | L2 | L3 | CWE |
| :---: | :--- | :---: | :---:| :---: | :---: |
| **5.2.1** | Xác minh rằng mọi đầu vào HTML không đáng tin cậy từ các trình soạn thảo WYSIWYG hoặc tương tự đều được làm sạch đúng cách bằng thư viện làm sạch HTML hoặc tính năng của framework. ([C5](https://owasp.org/www-project-proactive-controls/#div-numbering)) | ✓ | ✓ | ✓ | 116 |
| **5.2.2** | Xác minh rằng dữ liệu phi cấu trúc được làm sạch để thực thi các biện pháp an toàn như ký tự cho phép và độ dài. | ✓ | ✓ | ✓ | 138 |
| **5.2.3** | Xác minh rằng ứng dụng làm sạch đầu vào của người dùng trước khi chuyển cho các hệ thống thư để bảo vệ chống SMTP hoặc IMAP injection. | ✓ | ✓ | ✓ | 147 |
| **5.2.4** | Xác minh rằng ứng dụng tránh sử dụng eval() hoặc các tính năng thực thi mã động khác. Khi không có lựa chọn thay thế, mọi đầu vào của người dùng được đưa vào phải được làm sạch hoặc đặt trong sandbox trước khi được thực thi. | ✓ | ✓ | ✓ | 95 |
| **5.2.5** | Xác minh rằng ứng dụng bảo vệ chống các cuộc tấn công template injection bằng cách bảo đảm mọi đầu vào của người dùng được đưa vào đều được làm sạch hoặc đặt trong sandbox. | ✓ | ✓ | ✓ | 94 |
| **5.2.6** | Xác minh rằng ứng dụng bảo vệ chống các cuộc tấn công SSRF, bằng cách xác thực hoặc làm sạch dữ liệu không đáng tin cậy hoặc siêu dữ liệu tệp HTTP, chẳng hạn tên tệp và các trường nhập URL, và sử dụng danh sách cho phép các giao thức, tên miền, đường dẫn và cổng. | ✓ | ✓ | ✓ | 918 |
| **5.2.7** | Xác minh rằng ứng dụng làm sạch, vô hiệu hóa hoặc đặt trong sandbox nội dung có thể chứa script của Scalable Vector Graphics (SVG) do người dùng cung cấp, đặc biệt liên quan đến XSS phát sinh từ các script nội tuyến (inline) và foreignObject. | ✓ | ✓ | ✓ | 159 |
| **5.2.8** | Xác minh rằng ứng dụng làm sạch, vô hiệu hóa hoặc đặt trong sandbox nội dung ngôn ngữ template có thể chứa script hoặc biểu thức do người dùng cung cấp, chẳng hạn Markdown, CSS hoặc XSL stylesheet, BBCode, hoặc tương tự. | ✓ | ✓ | ✓ | 94 |

## V5.3 Mã hóa đầu ra và Ngăn chặn Injection

Mã hóa đầu ra gần hoặc kề với trình thông dịch đang sử dụng là then chốt đối với bảo mật của mọi ứng dụng. Thông thường, mã hóa đầu ra không được lưu trữ lâu dài, mà được dùng để làm cho đầu ra an toàn trong ngữ cảnh đầu ra phù hợp để sử dụng ngay. Việc không mã hóa đầu ra sẽ dẫn đến một ứng dụng không an toàn, có thể bị injection và không bảo mật.

| # | Mô tả | L1 | L2 | L3 | CWE |
| :---: | :--- | :---: | :---:| :---: | :---: |
| **5.3.1** | Xác minh rằng mã hóa đầu ra phù hợp với trình thông dịch và ngữ cảnh yêu cầu. Ví dụ, sử dụng các bộ mã hóa dành riêng cho giá trị HTML, thuộc tính HTML, JavaScript, tham số URL, HTTP header, SMTP và các loại khác tùy theo ngữ cảnh, đặc biệt đối với đầu vào không đáng tin cậy (ví dụ tên chứa Unicode hoặc dấu nháy đơn, chẳng hạn ねこ hoặc O'Hara). ([C4](https://owasp.org/www-project-proactive-controls/#div-numbering)) | ✓ | ✓ | ✓ | 116 |
| **5.3.2** | Xác minh rằng mã hóa đầu ra giữ nguyên bộ ký tự và locale do người dùng chọn, sao cho mọi điểm mã Unicode đều hợp lệ và được xử lý an toàn. ([C4](https://owasp.org/www-project-proactive-controls/#div-numbering)) | ✓ | ✓ | ✓ | 176 |
| **5.3.3** | Xác minh rằng việc thoát đầu ra theo ngữ cảnh, tốt nhất là tự động - hoặc trong trường hợp xấu nhất là thủ công - bảo vệ chống XSS dạng reflected, stored và DOM-based. ([C4](https://owasp.org/www-project-proactive-controls/#div-numbering)) | ✓ | ✓ | ✓ | 79 |
| **5.3.4** | Xác minh rằng việc chọn dữ liệu hoặc các truy vấn cơ sở dữ liệu (ví dụ SQL, HQL, ORM, NoSQL) sử dụng truy vấn tham số hóa, ORM, entity framework, hoặc được bảo vệ theo cách khác khỏi các cuộc tấn công database injection. ([C3](https://owasp.org/www-project-proactive-controls/#div-numbering)) | ✓ | ✓ | ✓ | 89 |
| **5.3.5** | Xác minh rằng khi không có cơ chế tham số hóa hoặc an toàn hơn, mã hóa đầu ra theo ngữ cảnh cụ thể được sử dụng để bảo vệ chống các cuộc tấn công injection, chẳng hạn dùng SQL escaping để bảo vệ chống SQL injection. ([C3, C4](https://owasp.org/www-project-proactive-controls/#div-numbering)) | ✓ | ✓ | ✓ | 89 |
| **5.3.6** | Xác minh rằng ứng dụng bảo vệ chống các cuộc tấn công JSON injection, JSON eval và đánh giá biểu thức JavaScript. ([C4](https://owasp.org/www-project-proactive-controls/#div-numbering)) | ✓ | ✓ | ✓ | 830 |
| **5.3.7** | Xác minh rằng ứng dụng bảo vệ chống các lỗ hổng LDAP injection, hoặc đã triển khai các biện pháp kiểm soát bảo mật cụ thể để ngăn chặn LDAP injection. ([C4](https://owasp.org/www-project-proactive-controls/#div-numbering)) | ✓ | ✓ | ✓ | 90 |
| **5.3.8** | Xác minh rằng ứng dụng bảo vệ chống OS command injection và các lệnh gọi hệ điều hành sử dụng truy vấn HĐH tham số hóa hoặc sử dụng mã hóa đầu ra dòng lệnh theo ngữ cảnh. ([C4](https://owasp.org/www-project-proactive-controls/#div-numbering)) | ✓ | ✓ | ✓ | 78 |
| **5.3.9** | Xác minh rằng ứng dụng bảo vệ chống các cuộc tấn công Local File Inclusion (LFI) hoặc Remote File Inclusion (RFI). | ✓ | ✓ | ✓ | 829 |
| **5.3.10** | Xác minh rằng ứng dụng bảo vệ chống các cuộc tấn công XPath injection hoặc XML injection. ([C4](https://owasp.org/www-project-proactive-controls/#div-numbering)) | ✓ | ✓ | ✓ | 643 |

Lưu ý: Sử dụng truy vấn tham số hóa hoặc thoát SQL không phải lúc nào cũng đủ; tên bảng và tên cột, ORDER BY, v.v. không thể được thoát. Việc đưa dữ liệu do người dùng cung cấp đã được thoát vào các vị trí này dẫn đến truy vấn thất bại hoặc SQL injection.

Lưu ý: Định dạng SVG cho phép rõ ràng script ECMA trong hầu hết mọi ngữ cảnh, vì vậy có thể không thể chặn hoàn toàn mọi vector XSS qua SVG. Nếu bắt buộc phải cho tải lên SVG, chúng tôi đặc biệt khuyến nghị phục vụ các tệp được tải lên này dưới dạng text/plain hoặc sử dụng một tên miền nội dung do người dùng cung cấp riêng biệt để ngăn XSS thành công chiếm quyền kiểm soát ứng dụng.

## V5.4 Bộ nhớ, Chuỗi và Mã không được quản lý

Các yêu cầu sau chỉ áp dụng khi ứng dụng sử dụng ngôn ngữ lập trình hệ thống hoặc mã không được quản lý (unmanaged code).

| # | Mô tả | L1 | L2 | L3 | CWE |
| :---: | :--- | :---: | :---:| :---: | :---: |
| **5.4.1** | Xác minh rằng ứng dụng sử dụng chuỗi an toàn bộ nhớ, sao chép bộ nhớ an toàn hơn và phép toán con trỏ an toàn để phát hiện hoặc ngăn chặn tràn stack, buffer hoặc heap. | | ✓ | ✓ | 120 |
| **5.4.2** | Xác minh rằng chuỗi định dạng (format string) không nhận đầu vào có khả năng độc hại, và là hằng số. | | ✓ | ✓ | 134 |
| **5.4.3** | Xác minh rằng các kỹ thuật kiểm tra dấu, phạm vi và xác thực đầu vào được sử dụng để ngăn tràn số nguyên. | | ✓ | ✓ | 190 |

## V5.5 Ngăn chặn Deserialization

| # | Mô tả | L1 | L2 | L3 | CWE |
| :---: | :--- | :---: | :---:| :---: | :---: |
| **5.5.1** | Xác minh rằng các đối tượng được tuần tự hóa (serialized) sử dụng kiểm tra tính toàn vẹn hoặc được mã hóa để ngăn việc tạo đối tượng độc hại hoặc giả mạo dữ liệu. ([C5](https://owasp.org/www-project-proactive-controls/#div-numbering)) | ✓ | ✓ | ✓ | 502 |
| **5.5.2** | Xác minh rằng ứng dụng giới hạn đúng cách các trình phân tích cú pháp XML chỉ dùng cấu hình hạn chế nhất có thể và bảo đảm các tính năng không an toàn như phân giải thực thể bên ngoài bị vô hiệu hóa để ngăn các cuộc tấn công XML eXternal Entity (XXE). | ✓ | ✓ | ✓ | 611 |
| **5.5.3** | Xác minh rằng việc giải tuần tự hóa (deserialization) dữ liệu không đáng tin cậy được tránh hoặc được bảo vệ, cả trong mã tùy chỉnh lẫn thư viện bên thứ ba (chẳng hạn các trình phân tích JSON, XML và YAML). | ✓ | ✓ | ✓ | 502 |
| **5.5.4** | Xác minh rằng khi phân tích JSON trong trình duyệt hoặc backend dựa trên JavaScript, JSON.parse được sử dụng để phân tích tài liệu JSON. Không dùng eval() để phân tích JSON. | ✓ | ✓ | ✓ | 95 |

## Tài liệu tham khảo

Để biết thêm thông tin, xem thêm:

* [OWASP Testing Guide 4.0: Input Validation Testing](https://owasp.org/www-project-web-security-testing-guide/v41/4-Web_Application_Security_Testing/07-Input_Validation_Testing/README.html)
* [OWASP Cheat Sheet: Input Validation](https://cheatsheetseries.owasp.org/cheatsheets/Input_Validation_Cheat_Sheet.html)
* [OWASP Testing Guide 4.0: Testing for HTTP Parameter Pollution](https://owasp.org/www-project-web-security-testing-guide/v41/4-Web_Application_Security_Testing/07-Input_Validation_Testing/04-Testing_for_HTTP_Parameter_Pollution.html)
* [OWASP LDAP Injection Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/LDAP_Injection_Prevention_Cheat_Sheet.html)
* [OWASP Testing Guide 4.0: Client Side Testing](https://owasp.org/www-project-web-security-testing-guide/latest/4-Web_Application_Security_Testing/11-Client_Side_Testing/)
* [OWASP Cross Site Scripting Prevention Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Cross_Site_Scripting_Prevention_Cheat_Sheet.html)
* [OWASP DOM Based Cross Site Scripting Prevention Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/DOM_based_XSS_Prevention_Cheat_Sheet.html)
* [OWASP Java Encoding Project](https://owasp.org/owasp-java-encoder/)
* [OWASP Mass Assignment Prevention Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Mass_Assignment_Cheat_Sheet.html)
* [DOMPurify - Client-side HTML Sanitization Library](https://github.com/cure53/DOMPurify)
* [XML External Entity (XXE) Prevention Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/XML_External_Entity_Prevention_Cheat_Sheet.html)

Để biết thêm thông tin về tự động thoát (auto-escaping), xem:

* [Reducing XSS by way of Automatic Context-Aware Escaping in Template Systems](https://googleonlinesecurity.blogspot.com/2009/03/reducing-xss-by-way-of-automatic.html)
* [AngularJS Strict Contextual Escaping](https://docs.angularjs.org/api/ng/service/$sce)
* [AngularJS ngBind](https://docs.angularjs.org/api/ng/directive/ngBind)
* [Angular Sanitization](https://angular.io/guide/security#sanitization-and-security-contexts)
* [Angular Security](https://angular.io/guide/security)
* [ReactJS Escaping](https://reactjs.org/docs/introducing-jsx.html#jsx-prevents-injection-attacks)
* [Improperly Controlled Modification of Dynamically-Determined Object Attributes](https://cwe.mitre.org/data/definitions/915.html)

Để biết thêm thông tin về deserialization, xem:

* [OWASP Deserialization Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Deserialization_Cheat_Sheet.html)
* [OWASP Deserialization of Untrusted Data Guide](https://owasp.org/www-community/vulnerabilities/Deserialization_of_untrusted_data)
