# V14 Cấu hình

## Mục tiêu kiểm soát

Bảo đảm rằng một ứng dụng được xác minh có:

* Một môi trường build an toàn, có thể lặp lại và có thể tự động hóa.
* Việc quản lý thư viện bên thứ ba, phụ thuộc (dependency) và cấu hình được củng cố (hardening) sao cho các thành phần lỗi thời hoặc không an toàn không được ứng dụng đưa vào.

Cấu hình của ứng dụng ngay khi cài đặt (out of the box) phải an toàn để đưa lên Internet, nghĩa là một cấu hình mặc định an toàn.

## V14.1 Build và Triển khai

Các build pipeline là nền tảng cho bảo mật có thể lặp lại - mỗi khi phát hiện điều gì không an toàn, có thể khắc phục trong mã nguồn, các script build hoặc triển khai, và kiểm thử tự động. Chúng tôi đặc biệt khuyến khích sử dụng các build pipeline có kiểm tra bảo mật và phụ thuộc tự động, cảnh báo hoặc làm hỏng build để ngăn các vấn đề bảo mật đã biết được triển khai lên môi trường production. Các bước thủ công thực hiện không đều đặn trực tiếp dẫn đến các sai sót bảo mật có thể tránh được.

Khi ngành công nghiệp chuyển sang mô hình DevSecOps, điều quan trọng là bảo đảm tính sẵn sàng và toàn vẹn liên tục của việc triển khai và cấu hình để đạt được trạng thái "known good" (đã biết là tốt). Trước đây, nếu một hệ thống bị tấn công, phải mất từ vài ngày đến vài tháng để chứng minh rằng không có xâm nhập nào nữa xảy ra. Ngày nay, với sự xuất hiện của hạ tầng định nghĩa bằng phần mềm, triển khai A/B nhanh không gián đoạn, và các bản build container hóa tự động, có thể tự động và liên tục build, củng cố và triển khai một bản thay thế "known good" cho bất kỳ hệ thống nào bị xâm phạm.

Nếu các mô hình truyền thống vẫn đang được sử dụng, thì phải thực hiện các bước thủ công để củng cố và sao lưu cấu hình đó nhằm cho phép thay thế nhanh chóng các hệ thống bị xâm phạm bằng các hệ thống có độ toàn vẹn cao, không bị xâm phạm.

Việc tuân thủ phần này đòi hỏi một hệ thống build tự động, và quyền truy cập vào các script build và triển khai.

| # | Mô tả | L1 | L2 | L3 | CWE |
| :---: | :--- | :---: | :---:| :---: | :---: |
| **14.1.1** | Xác minh rằng các quy trình build và triển khai ứng dụng được thực hiện một cách an toàn và có thể lặp lại, chẳng hạn tự động hóa CI / CD, quản lý cấu hình tự động, và các script triển khai tự động. | | ✓ | ✓ | |
| **14.1.2** | Xác minh rằng các cờ trình biên dịch (compiler flags) được cấu hình để bật tất cả các biện pháp bảo vệ và cảnh báo tràn bộ đệm (buffer overflow) hiện có, bao gồm ngẫu nhiên hóa stack, ngăn thực thi dữ liệu (data execution prevention), và làm hỏng build nếu phát hiện các thao tác con trỏ, bộ nhớ, chuỗi định dạng, số nguyên hoặc chuỗi không an toàn. | | ✓ | ✓ | 120 |
| **14.1.3** | Xác minh rằng cấu hình máy chủ được củng cố theo khuyến nghị của máy chủ ứng dụng và các framework đang sử dụng. | | ✓ | ✓ | 16 |
| **14.1.4** | Xác minh rằng ứng dụng, cấu hình và tất cả các phụ thuộc có thể được triển khai lại bằng các script triển khai tự động, được xây dựng từ một runbook đã được tài liệu hóa và kiểm thử trong một khoảng thời gian hợp lý, hoặc được khôi phục từ bản sao lưu kịp thời. | | ✓ | ✓ | |
| **14.1.5** | Xác minh rằng các quản trị viên được ủy quyền có thể xác minh tính toàn vẹn của tất cả các cấu hình liên quan đến bảo mật để phát hiện sự can thiệp. | | | ✓ | |

## V14.2 Phụ thuộc

Quản lý phụ thuộc là yếu tố then chốt cho việc vận hành an toàn của mọi ứng dụng thuộc mọi loại. Việc không cập nhật các phụ thuộc lỗi thời hoặc không an toàn là nguyên nhân gốc rễ của các cuộc tấn công lớn nhất và tốn kém nhất cho đến nay.

Lưu ý: Ở Cấp độ 1, việc tuân thủ 14.2.1 liên quan đến quan sát hoặc phát hiện các thư viện và thành phần phía máy khách và khác, thay vì phân tích mã tĩnh hoặc phân tích phụ thuộc tại thời điểm build chính xác hơn. Các kỹ thuật chính xác hơn này có thể được phát hiện thông qua phỏng vấn nếu cần.

| # | Mô tả | L1 | L2 | L3 | CWE |
| :---: | :--- | :---: | :---:| :---: | :---: |
| **14.2.1** | Xác minh rằng tất cả các thành phần đều được cập nhật, tốt nhất là sử dụng công cụ kiểm tra phụ thuộc trong quá trình build hoặc biên dịch. ([C2](https://owasp.org/www-project-proactive-controls/#div-numbering)) | ✓ | ✓ | ✓ | 1026 |
| **14.2.2** | Xác minh rằng tất cả các tính năng, tài liệu, ứng dụng mẫu và cấu hình không cần thiết đều được gỡ bỏ. | ✓ | ✓ | ✓ | 1002 |
| **14.2.3** | Xác minh rằng nếu các tài sản của ứng dụng, chẳng hạn thư viện JavaScript, CSS hoặc web font, được lưu trữ bên ngoài trên Mạng phân phối nội dung (CDN) hoặc nhà cung cấp bên ngoài, thì Subresource Integrity (SRI) được sử dụng để xác thực tính toàn vẹn của tài sản. | ✓ | ✓ | ✓ | 829 |
| **14.2.4** | Xác minh rằng các thành phần bên thứ ba đến từ các kho (repository) được xác định trước, đáng tin cậy và được duy trì liên tục. ([C2](https://owasp.org/www-project-proactive-controls/#div-numbering)) | | ✓ | ✓ | 829 |
| **14.2.5** | Xác minh rằng một Software Bill of Materials (SBOM) được duy trì cho tất cả các thư viện bên thứ ba đang sử dụng. ([C2](https://owasp.org/www-project-proactive-controls/#div-numbering)) | | ✓ | ✓ | |
| **14.2.6** | Xác minh rằng bề mặt tấn công được giảm bằng cách đặt các thư viện bên thứ ba vào sandbox hoặc đóng gói chúng để chỉ phơi bày hành vi cần thiết cho ứng dụng. ([C2](https://owasp.org/www-project-proactive-controls/#div-numbering)) | | ✓ | ✓ | 265 |

## V14.3 Tiết lộ bảo mật ngoài ý muốn

Cấu hình cho môi trường production cần được củng cố để bảo vệ chống các cuộc tấn công phổ biến, chẳng hạn console gỡ lỗi (debug), nâng cao rào cản đối với các cuộc tấn công Cross-site Scripting (XSS) và Remote File Inclusion (RFI), và loại bỏ các "lỗ hổng" khám phá thông tin tầm thường vốn là dấu hiệu không mong muốn của nhiều báo cáo kiểm thử xâm nhập. Nhiều vấn đề trong số này hiếm khi được đánh giá là rủi ro đáng kể, nhưng chúng được kết hợp chuỗi với các lỗ hổng khác. Nếu các vấn đề này không xuất hiện theo mặc định, rào cản trước khi hầu hết các cuộc tấn công thành công sẽ được nâng cao.

| # | Mô tả | L1 | L2 | L3 | CWE |
| :---: | :--- | :---: | :---:| :---: | :---: |
| **14.3.1** | [ĐÃ XÓA, TRÙNG VỚI 7.4.1] | | | | |
| **14.3.2** | Xác minh rằng các chế độ gỡ lỗi của máy chủ web hoặc máy chủ ứng dụng và của framework ứng dụng bị vô hiệu hóa trong production để loại bỏ các tính năng gỡ lỗi, console dành cho nhà phát triển và các tiết lộ bảo mật ngoài ý muốn. | ✓ | ✓ | ✓ | 497 |
| **14.3.3** | Xác minh rằng các tiêu đề HTTP hoặc bất kỳ phần nào của phản hồi HTTP không để lộ thông tin phiên bản chi tiết của các thành phần hệ thống. | ✓ | ✓ | ✓ | 200 |

## V14.4 Tiêu đề bảo mật HTTP

| # | Mô tả | L1 | L2 | L3 | CWE |
| :---: | :--- | :---: | :---:| :---: | :---: |
| **14.4.1** | Xác minh rằng mọi phản hồi HTTP đều chứa tiêu đề Content-Type. Đồng thời chỉ định một bộ ký tự an toàn (ví dụ UTF-8, ISO-8859-1) nếu loại nội dung là text/*, /+xml và application/xml. Nội dung phải khớp với tiêu đề Content-Type được cung cấp. | ✓ | ✓ | ✓ | 173 |
| **14.4.2** | Xác minh rằng tất cả các phản hồi API đều chứa tiêu đề Content-Disposition: attachment; filename="api.json" (hoặc tên tệp phù hợp khác cho loại nội dung). | ✓ | ✓ | ✓ | 116 |
| **14.4.3** | Xác minh rằng có tiêu đề phản hồi Content Security Policy (CSP) giúp giảm thiểu tác động của các cuộc tấn công XSS như các lỗ hổng chèn HTML, DOM, JSON và JavaScript. | ✓ | ✓ | ✓ | 1021 |
| **14.4.4** | Xác minh rằng tất cả các phản hồi đều chứa tiêu đề X-Content-Type-Options: nosniff. | ✓ | ✓ | ✓ | 116 |
| **14.4.5** | Xác minh rằng tiêu đề Strict-Transport-Security được đưa vào tất cả các phản hồi và cho tất cả các tên miền phụ, chẳng hạn Strict-Transport-Security: max-age=15724800; includeSubdomains. | ✓ | ✓ | ✓ | 523 |
| **14.4.6** | Xác minh rằng tiêu đề Referrer-Policy phù hợp được đưa vào để tránh để lộ thông tin nhạy cảm trong URL qua tiêu đề Referer cho các bên không đáng tin cậy. | ✓ | ✓ | ✓ | 116 |
| **14.4.7** | Xác minh rằng nội dung của ứng dụng web mặc định không thể được nhúng vào trang web của bên thứ ba và việc nhúng các tài nguyên cụ thể chỉ được cho phép khi cần thiết bằng cách sử dụng các tiêu đề phản hồi Content-Security-Policy: frame-ancestors và X-Frame-Options phù hợp. | ✓ | ✓ | ✓ | 1021 |

## V14.5 Kiểm tra hợp lệ tiêu đề yêu cầu HTTP

| # | Mô tả | L1 | L2 | L3 | CWE |
| :---: | :--- | :---: | :---:| :---: | :---: |
| **14.5.1** | Xác minh rằng máy chủ ứng dụng chỉ chấp nhận các phương thức HTTP mà ứng dụng/API đang sử dụng, bao gồm cả OPTIONS pre-flight, và ghi nhật ký/cảnh báo đối với bất kỳ yêu cầu nào không hợp lệ với ngữ cảnh ứng dụng. | ✓ | ✓ | ✓ | 749 |
| **14.5.2** | Xác minh rằng tiêu đề Origin được cung cấp không được sử dụng cho các quyết định xác thực hoặc kiểm soát truy cập, vì tiêu đề Origin có thể dễ dàng bị kẻ tấn công thay đổi. | ✓ | ✓ | ✓ | 346 |
| **14.5.3** | Xác minh rằng tiêu đề Access-Control-Allow-Origin của Cross-Origin Resource Sharing (CORS) sử dụng danh sách cho phép nghiêm ngặt gồm các tên miền và tên miền phụ đáng tin cậy để đối chiếu và không hỗ trợ origin "null". | ✓ | ✓ | ✓ | 346 |
| **14.5.4** | Xác minh rằng các tiêu đề HTTP do proxy đáng tin cậy hoặc các thiết bị SSO thêm vào, chẳng hạn bearer token, được ứng dụng xác thực. | | ✓ | ✓ | 306 |

## Tài liệu tham khảo

Để biết thêm thông tin, xem thêm:

* [OWASP Web Security Testing Guide 4.1: Testing for HTTP Verb Tampering]( https://owasp.org/www-project-web-security-testing-guide/v41/4-Web_Application_Security_Testing/07-Input_Validation_Testing/03-Testing_for_HTTP_Verb_Tampering.html)
* Việc thêm Content-Disposition vào các phản hồi API giúp ngăn chặn nhiều cuộc tấn công dựa trên sự hiểu nhầm về kiểu MIME giữa máy khách và máy chủ, và tùy chọn "filename" đặc biệt giúp ngăn chặn [các cuộc tấn công Reflected File Download.](https://www.blackhat.com/docs/eu-14/materials/eu-14-Hafif-Reflected-File-Download-A-New-Web-Attack-Vector.pdf)
* [Content Security Policy Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Content_Security_Policy_Cheat_Sheet.html)
* [Exploiting CORS misconfiguration for BitCoins and Bounties](https://portswigger.net/blog/exploiting-cors-misconfigurations-for-bitcoins-and-bounties)
* [OWASP Web Security Testing Guide 4.1: Configuration and Deployment Management Testing](https://owasp.org/www-project-web-security-testing-guide/v41/4-Web_Application_Security_Testing/02-Configuration_and_Deployment_Management_Testing/README.html)
* [Sandboxing third party components](https://cheatsheetseries.owasp.org/cheatsheets/Third_Party_Javascript_Management_Cheat_Sheet.html#sandboxing-content)
