# V6 Mật mã lưu trữ

## Mục tiêu kiểm soát

Đảm bảo rằng một ứng dụng đã được xác minh đáp ứng các yêu cầu cấp cao sau:

* Tất cả các mô-đun mật mã thất bại theo cách an toàn và các lỗi được xử lý đúng cách.
* Sử dụng bộ tạo số ngẫu nhiên phù hợp.
* Quyền truy cập vào các khóa được quản lý an toàn.

## V6.1 Phân loại dữ liệu

Tài sản quan trọng nhất là dữ liệu được ứng dụng xử lý, lưu trữ hoặc truyền tải. Luôn thực hiện đánh giá tác động quyền riêng tư để phân loại đúng nhu cầu bảo vệ dữ liệu của mọi dữ liệu được lưu trữ.

| # | Mô tả | L1 | L2 | L3 | CWE |
| :---: | :--- | :---: | :---:| :---: | :---: |
| **6.1.1** | Xác minh rằng dữ liệu riêng tư chịu sự điều chỉnh được lưu trữ ở dạng mã hóa khi ở trạng thái nghỉ (at rest), chẳng hạn Thông tin nhận dạng cá nhân (PII), thông tin cá nhân nhạy cảm, hoặc dữ liệu được đánh giá là có khả năng thuộc phạm vi điều chỉnh của GDPR của EU. | | ✓ | ✓ | 311 |
| **6.1.2** | Xác minh rằng dữ liệu sức khỏe chịu sự điều chỉnh được lưu trữ ở dạng mã hóa khi ở trạng thái nghỉ, chẳng hạn hồ sơ y tế, chi tiết thiết bị y tế, hoặc hồ sơ nghiên cứu đã bị giải ẩn danh. | | ✓ | ✓ | 311 |
| **6.1.3** | Xác minh rằng dữ liệu tài chính chịu sự điều chỉnh được lưu trữ ở dạng mã hóa khi ở trạng thái nghỉ, chẳng hạn tài khoản tài chính, các khoản vỡ nợ hoặc lịch sử tín dụng, hồ sơ thuế, lịch sử trả lương, người thụ hưởng, hoặc hồ sơ thị trường hay nghiên cứu đã bị giải ẩn danh. | | ✓ | ✓ | 311 |

## V6.2 Thuật toán

Những tiến bộ gần đây trong mật mã học có nghĩa là các thuật toán và độ dài khóa trước đây an toàn nay không còn an toàn hoặc đủ để bảo vệ dữ liệu. Do đó, phải có khả năng thay đổi thuật toán.

Mặc dù phần này không dễ kiểm thử xâm nhập, lập trình viên nên coi toàn bộ phần này là bắt buộc dù L1 không có ở hầu hết các hạng mục.

| # | Mô tả | L1 | L2 | L3 | CWE |
| :---: | :--- | :---: | :---:| :---: | :---: |
| **6.2.1** | Xác minh rằng tất cả các mô-đun mật mã thất bại một cách an toàn, và các lỗi được xử lý theo cách không cho phép các cuộc tấn công Padding Oracle. | ✓ | ✓ | ✓ | 310 |
| **6.2.2** | Xác minh rằng sử dụng các thuật toán, chế độ và thư viện mật mã đã được ngành kiểm chứng hoặc được chính phủ phê duyệt, thay vì mật mã tự viết. ([C8](https://owasp.org/www-project-proactive-controls/#div-numbering)) | | ✓ | ✓ | 327 |
| **6.2.3** | Xác minh rằng vectơ khởi tạo mã hóa, cấu hình mã (cipher) và các chế độ khối được cấu hình an toàn theo khuyến nghị mới nhất. | | ✓ | ✓ | 326 |
| **6.2.4** | Xác minh rằng các thuật toán số ngẫu nhiên, mã hóa hoặc băm, độ dài khóa, số vòng, mã (cipher) hoặc chế độ có thể được cấu hình lại, nâng cấp hoặc thay thế bất kỳ lúc nào, để bảo vệ chống lại các sự cố phá vỡ mật mã. ([C8](https://owasp.org/www-project-proactive-controls/#div-numbering)) | | ✓ | ✓ | 326 |
| **6.2.5** | Xác minh rằng không sử dụng các chế độ khối đã biết là không an toàn (ví dụ ECB, v.v.), các chế độ đệm (padding) (ví dụ PKCS#1 v1.5, v.v.), các mã có kích thước khối nhỏ (ví dụ Triple-DES, Blowfish, v.v.) và các thuật toán băm yếu (ví dụ MD5, SHA1, v.v.), trừ khi cần để tương thích ngược. | | ✓ | ✓ | 326 |
| **6.2.6** | Xác minh rằng nonce, vectơ khởi tạo và các số dùng một lần khác không được sử dụng quá một lần với một khóa mã hóa nhất định. Phương pháp sinh phải phù hợp với thuật toán đang dùng. | | ✓ | ✓ | 326 |
| **6.2.7** | Xác minh rằng dữ liệu được mã hóa được xác thực thông qua chữ ký, các chế độ mã có xác thực (authenticated cipher mode) hoặc HMAC để bảo đảm bản mã không bị bên không được phép thay đổi. | | | ✓ | 326 |
| **6.2.8** | Xác minh rằng tất cả các phép toán mật mã có thời gian không đổi (constant-time), không có các phép toán 'đoản mạch' (short-circuit) trong so sánh, tính toán hoặc giá trị trả về, để tránh rò rỉ thông tin. | | | ✓ | 385 |

## V6.3 Giá trị ngẫu nhiên

Việc sinh số giả ngẫu nhiên (PRNG) thực sự đúng cách là cực kỳ khó. Nhìn chung, các nguồn entropy tốt trong một hệ thống sẽ nhanh chóng cạn kiệt nếu bị dùng quá mức, nhưng các nguồn có độ ngẫu nhiên thấp hơn có thể dẫn đến khóa và bí mật có thể đoán trước được.

| # | Mô tả | L1 | L2 | L3 | CWE |
| :---: | :--- | :---: | :---:| :---: | :---: |
| **6.3.1** | Xác minh rằng tất cả số ngẫu nhiên, tên tệp ngẫu nhiên, GUID ngẫu nhiên và chuỗi ngẫu nhiên được sinh bằng bộ sinh số ngẫu nhiên an toàn về mật mã đã được phê duyệt của mô-đun mật mã, khi các giá trị ngẫu nhiên này nhằm mục đích không thể bị kẻ tấn công đoán ra. | | ✓ | ✓ | 338 |
| **6.3.2** | Xác minh rằng các GUID ngẫu nhiên được tạo bằng thuật toán GUID v4 và một Bộ sinh số giả ngẫu nhiên an toàn về mật mã (CSPRNG). Các GUID được tạo bằng bộ sinh số giả ngẫu nhiên khác có thể đoán trước được. | | ✓ | ✓ | 338 |
| **6.3.3** | Xác minh rằng các số ngẫu nhiên được tạo với entropy phù hợp ngay cả khi ứng dụng chịu tải nặng, hoặc ứng dụng suy giảm một cách có kiểm soát trong những trường hợp như vậy. | | | ✓ | 338 |

## V6.4 Quản lý bí mật

Mặc dù phần này không dễ kiểm thử xâm nhập, lập trình viên nên coi toàn bộ phần này là bắt buộc dù L1 không có ở hầu hết các hạng mục.

| # | Mô tả | L1 | L2 | L3 | CWE |
| :---: | :--- | :---: | :---:| :---: | :---: |
| **6.4.1** | Xác minh rằng một giải pháp quản lý bí mật như key vault được sử dụng để tạo, lưu trữ, kiểm soát truy cập và hủy bí mật một cách an toàn. ([C8](https://owasp.org/www-project-proactive-controls/#div-numbering)) | | ✓ | ✓ | 798 |
| **6.4.2** | Xác minh rằng vật liệu khóa không bị lộ ra cho ứng dụng mà thay vào đó sử dụng một mô-đun bảo mật cô lập như vault cho các phép toán mật mã. ([C8](https://owasp.org/www-project-proactive-controls/#div-numbering)) | | ✓ | ✓ | 320 |

## Tài liệu tham khảo

Để biết thêm thông tin, xem thêm:

* [OWASP Testing Guide 4.0: Testing for weak Cryptography](https://owasp.org/www-project-web-security-testing-guide/v41/4-Web_Application_Security_Testing/09-Testing_for_Weak_Cryptography/README.html)
* [OWASP Cheat Sheet: Cryptographic Storage](https://cheatsheetseries.owasp.org/cheatsheets/Cryptographic_Storage_Cheat_Sheet.html)
* [FIPS 140-2](https://csrc.nist.gov/publications/detail/fips/140/2/final)
