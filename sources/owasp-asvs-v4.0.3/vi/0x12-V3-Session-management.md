# V3 Quản lý phiên

## Mục tiêu kiểm soát

Một trong những thành phần cốt lõi của bất kỳ ứng dụng web hoặc API có trạng thái nào là cơ chế mà nó dùng để kiểm soát và duy trì trạng thái cho người dùng hoặc thiết bị tương tác với nó. Quản lý phiên biến một giao thức phi trạng thái thành có trạng thái, điều này rất quan trọng để phân biệt các người dùng hoặc thiết bị khác nhau.

Bảo đảm rằng một ứng dụng đã được xác minh đáp ứng các yêu cầu quản lý phiên cấp cao sau:

* Phiên là duy nhất cho từng cá nhân và không thể bị đoán hoặc chia sẻ.
* Phiên bị vô hiệu hóa khi không còn cần thiết và hết thời gian chờ trong các giai đoạn không hoạt động.

Như đã nêu trước đó, các yêu cầu này đã được điều chỉnh để trở thành một tập con tuân thủ của các biện pháp kiểm soát NIST 800-63b được chọn lọc, tập trung vào các mối đe dọa phổ biến và các điểm yếu xác thực thường bị khai thác. Các yêu cầu xác minh trước đây đã bị loại bỏ, loại trùng lặp, hoặc trong hầu hết trường hợp được điều chỉnh để bám sát ý định của các yêu cầu bắt buộc của [NIST 800-63b](https://pages.nist.gov/800-63-3/sp800-63b.html).

## Yêu cầu xác minh bảo mật

## V3.1 Bảo mật quản lý phiên cơ bản

| # | Mô tả | L1 | L2 | L3 | CWE | [NIST &sect;](https://pages.nist.gov/800-63-3/sp800-63b.html) |
| :---: | :--- | :---: | :---:| :---: | :---: | :---: |
| **3.1.1** | Xác minh rằng ứng dụng không bao giờ để lộ token phiên trong các tham số URL. | ✓ | ✓ | ✓ | 598 | |

## V3.2 Ràng buộc phiên

| # | Mô tả | L1 | L2 | L3 | CWE | [NIST &sect;](https://pages.nist.gov/800-63-3/sp800-63b.html) |
| :---: | :--- | :---: | :---:| :---: | :---: | :---: |
| **3.2.1** | Xác minh rằng ứng dụng tạo token phiên mới khi người dùng xác thực. ([C6](https://owasp.org/www-project-proactive-controls/#div-numbering)) | ✓ | ✓ | ✓ | 384 | 7.1 |
| **3.2.2** | Xác minh rằng token phiên có ít nhất 64 bit entropy. ([C6](https://owasp.org/www-project-proactive-controls/#div-numbering)) | ✓ | ✓ | ✓ | 331 | 7.1 |
| **3.2.3** | Xác minh rằng ứng dụng chỉ lưu token phiên trong trình duyệt bằng các phương pháp an toàn như cookie được bảo vệ phù hợp (xem mục 3.4) hoặc HTML 5 session storage. | ✓ | ✓ | ✓ | 539 | 7.1 |
| **3.2.4** | Xác minh rằng token phiên được tạo bằng các thuật toán mật mã được phê duyệt. ([C6](https://owasp.org/www-project-proactive-controls/#div-numbering)) | | ✓ | ✓ | 331 | 7.1 |

TLS hoặc một kênh truyền tải an toàn khác là bắt buộc đối với quản lý phiên. Nội dung này được đề cập trong chương Bảo mật truyền thông.

## V3.3 Kết thúc phiên

Thời gian chờ phiên đã được điều chỉnh theo NIST 800-63, vốn cho phép thời gian chờ phiên dài hơn nhiều so với mức các tiêu chuẩn bảo mật truyền thống cho phép. Các tổ chức nên xem lại bảng dưới đây, và nếu mong muốn thời gian chờ dài hơn dựa trên rủi ro của ứng dụng, giá trị NIST nên là giới hạn trên của thời gian chờ không hoạt động của phiên.

L1 trong ngữ cảnh này là IAL1/AAL1, L2 là IAL2/AAL3, L3 là IAL3/AAL3. Đối với IAL2/AAL2 và IAL3/AAL3, thời gian không hoạt động ngắn hơn là giới hạn dưới của thời gian không hoạt động để bị đăng xuất hoặc phải xác thực lại nhằm tiếp tục phiên.

| # | Mô tả | L1 | L2 | L3 | CWE | [NIST &sect;](https://pages.nist.gov/800-63-3/sp800-63b.html) |
| :---: | :--- | :---: | :---:| :---: | :---: | :---: |
| **3.3.1** | Xác minh rằng đăng xuất và hết hạn làm vô hiệu hóa token phiên, sao cho nút quay lại hoặc một bên phụ thuộc (relying party) phía sau không tiếp tục phiên đã xác thực, bao gồm giữa các bên phụ thuộc. ([C6](https://owasp.org/www-project-proactive-controls/#div-numbering)) | ✓ | ✓ | ✓ | 613 | 7.1 |
| **3.3.2** | Nếu các bộ xác thực cho phép người dùng duy trì trạng thái đăng nhập, xác minh rằng việc xác thực lại diễn ra định kỳ cả khi đang sử dụng tích cực hoặc sau một khoảng thời gian không hoạt động. ([C6](https://owasp.org/www-project-proactive-controls/#div-numbering)) | 30 ngày | 12 giờ hoặc 30 phút không hoạt động, 2FA tùy chọn | 12 giờ hoặc 15 phút không hoạt động, kèm 2FA | 613 | 7.2 |
| **3.3.3** | Xác minh rằng ứng dụng cung cấp tùy chọn chấm dứt tất cả các phiên đang hoạt động khác sau khi đổi mật khẩu thành công (bao gồm đổi qua đặt lại/khôi phục mật khẩu), và điều này có hiệu lực trên toàn ứng dụng, đăng nhập liên kết (nếu có) và mọi bên phụ thuộc. | | ✓ | ✓ | 613 | |
| **3.3.4** | Xác minh rằng người dùng có thể xem và (sau khi nhập lại thông tin đăng nhập) đăng xuất khỏi bất kỳ hoặc tất cả các phiên và thiết bị đang hoạt động. | | ✓ | ✓ | 613 | 7.1 |

## V3.4 Quản lý phiên dựa trên cookie

| # | Mô tả | L1 | L2 | L3 | CWE | [NIST &sect;](https://pages.nist.gov/800-63-3/sp800-63b.html) |
| :---: | :--- | :---: | :---:| :---: | :---: | :---: |
| **3.4.1** | Xác minh rằng token phiên dựa trên cookie có thuộc tính 'Secure' được đặt. ([C6](https://owasp.org/www-project-proactive-controls/#div-numbering)) | ✓ | ✓ | ✓ | 614 | 7.1.1 |
| **3.4.2** | Xác minh rằng token phiên dựa trên cookie có thuộc tính 'HttpOnly' được đặt. ([C6](https://owasp.org/www-project-proactive-controls/#div-numbering)) | ✓ | ✓ | ✓ | 1004 | 7.1.1 |
| **3.4.3** | Xác minh rằng token phiên dựa trên cookie sử dụng thuộc tính 'SameSite' để hạn chế mức độ phơi nhiễm trước các cuộc tấn công giả mạo yêu cầu chéo trang (cross-site request forgery). ([C6](https://owasp.org/www-project-proactive-controls/#div-numbering)) | ✓ | ✓ | ✓ | 16 | 7.1.1 |
| **3.4.4** | Xác minh rằng token phiên dựa trên cookie dùng tiền tố "__Host-" để cookie chỉ được gửi đến máy chủ đã đặt cookie ban đầu. | ✓ | ✓ | ✓ | 16 | 7.1.1 |
| **3.4.5** | Xác minh rằng nếu ứng dụng được công bố dưới một tên miền cùng với các ứng dụng khác có đặt hoặc dùng cookie phiên có thể làm lộ cookie phiên, hãy đặt thuộc tính path trong token phiên dựa trên cookie bằng đường dẫn chính xác nhất có thể. ([C6](https://owasp.org/www-project-proactive-controls/#div-numbering)) | ✓ | ✓ | ✓ | 16 | 7.1.1 |

## V3.5 Quản lý phiên dựa trên token

Quản lý phiên dựa trên token bao gồm JWT, OAuth, SAML và khóa API. Trong số này, khóa API được biết là yếu và không nên được dùng trong mã mới.

| # | Mô tả | L1 | L2 | L3 | CWE | [NIST &sect;](https://pages.nist.gov/800-63-3/sp800-63b.html) |
| :---: | :--- | :---: | :---:| :---: | :---: | :---: |
| **3.5.1** | Xác minh rằng ứng dụng cho phép người dùng thu hồi các token OAuth hình thành quan hệ tin cậy với các ứng dụng được liên kết. | | ✓ | ✓ | 290 | 7.1.2 |
| **3.5.2** | Xác minh rằng ứng dụng dùng token phiên thay vì các bí mật và khóa API tĩnh, ngoại trừ các triển khai cũ (legacy). | | ✓ | ✓ | 798 | |
| **3.5.3** | Xác minh rằng token phiên phi trạng thái (stateless) sử dụng chữ ký số, mã hóa và các biện pháp đối phó khác để bảo vệ chống lại các cuộc tấn công giả mạo/can thiệp (tampering), bao bọc (enveloping), phát lại (replay), mật mã rỗng (null cipher) và thay thế khóa (key substitution). | | ✓ | ✓ | 345 | |

## V3.6 Xác thực lại liên kết

Phần này liên quan đến những người viết mã Relying Party (RP) hoặc Credential Service Provider (CSP). Nếu dựa vào mã triển khai các tính năng này, hãy bảo đảm các vấn đề này được xử lý đúng.

| # | Mô tả | L1 | L2 | L3 | CWE | [NIST &sect;](https://pages.nist.gov/800-63-3/sp800-63b.html) |
| :---: | :--- | :---: | :---:| :---: | :---: | :---: |
| **3.6.1** | Xác minh rằng các Relying Party (RP) chỉ định thời gian xác thực tối đa cho các Credential Service Provider (CSP) và các CSP xác thực lại người dùng nếu họ không dùng phiên trong khoảng thời gian đó. | | | ✓ | 613 | 7.2.1 |
| **3.6.2** | Xác minh rằng các Credential Service Provider (CSP) thông báo cho các Relying Party (RP) về sự kiện xác thực gần nhất, để RP xác định có cần xác thực lại người dùng hay không. | | | ✓ | 613 | 7.2.1 |

## V3.7 Phòng vệ trước các hình thức khai thác quản lý phiên

Có một số ít cuộc tấn công quản lý phiên, một số liên quan đến trải nghiệm người dùng (UX) của phiên. Trước đây, dựa trên các yêu cầu của ISO 27002, ASVS đã yêu cầu chặn nhiều phiên đồng thời. Việc chặn các phiên đồng thời không còn phù hợp, không chỉ vì người dùng hiện đại có nhiều thiết bị hoặc ứng dụng là API không có phiên trình duyệt, mà còn vì trong hầu hết các triển khai này, bộ xác thực sau cùng thắng, mà thường là kẻ tấn công. Phần này cung cấp hướng dẫn hàng đầu về việc ngăn cản, làm chậm và phát hiện các cuộc tấn công quản lý phiên bằng mã.

### Mô tả cuộc tấn công nửa mở (half-open)

Đầu năm 2018, một số tổ chức tài chính đã bị xâm phạm bằng thứ mà những kẻ tấn công gọi là "half-open attacks" (tấn công nửa mở). Thuật ngữ này đã trở nên quen thuộc trong ngành. Những kẻ tấn công đã tấn công nhiều tổ chức với các cơ sở mã độc quyền khác nhau, và thực tế dường như là các cơ sở mã khác nhau trong cùng một tổ chức. Tấn công nửa mở khai thác một lỗ hổng trong mẫu thiết kế thường gặp ở nhiều hệ thống xác thực, quản lý phiên và kiểm soát truy cập hiện có.

Kẻ tấn công bắt đầu một cuộc tấn công nửa mở bằng cách cố gắng khóa, đặt lại hoặc khôi phục một thông tin xác thực. Một mẫu thiết kế quản lý phiên phổ biến tái sử dụng các đối tượng/mô hình phiên hồ sơ người dùng giữa mã chưa xác thực, xác thực một phần (đặt lại mật khẩu, quên tên người dùng) và xác thực đầy đủ. Mẫu thiết kế này tạo ra một đối tượng hoặc token phiên hợp lệ chứa hồ sơ của nạn nhân, bao gồm giá trị băm mật khẩu và các vai trò. Nếu các kiểm tra kiểm soát truy cập trong controller hoặc router không xác minh đúng rằng người dùng đã đăng nhập đầy đủ, kẻ tấn công sẽ có thể hành động như người dùng đó. Các cuộc tấn công có thể bao gồm đổi mật khẩu của người dùng thành giá trị đã biết, cập nhật địa chỉ email để thực hiện đặt lại mật khẩu hợp lệ, vô hiệu hóa xác thực đa yếu tố hoặc đăng ký thiết bị MFA mới, tiết lộ hoặc thay đổi khóa API, v.v.

| # | Mô tả | L1 | L2 | L3 | CWE | [NIST &sect;](https://pages.nist.gov/800-63-3/sp800-63b.html) |
| :---: | :--- | :---: | :---:| :---: | :---: | :---: |
| **3.7.1** | Xác minh rằng ứng dụng bảo đảm một phiên đăng nhập đầy đủ, hợp lệ hoặc yêu cầu xác thực lại hoặc xác minh thứ cấp trước khi cho phép bất kỳ giao dịch nhạy cảm hoặc thay đổi tài khoản nào. | ✓ | ✓ | ✓ | 306 | |

## Tài liệu tham khảo

Để biết thêm thông tin, xem thêm:

* [OWASP Testing Guide 4.0: Session Management Testing](https://owasp.org/www-project-web-security-testing-guide/v41/4-Web_Application_Security_Testing/06-Session_Management_Testing/README.html)
* [OWASP Session Management Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Session_Management_Cheat_Sheet.html)
* [Set-Cookie __Host- prefix details](https://developer.mozilla.org/en-US/docs/Web/HTTP/Headers/Set-Cookie#Directives)
