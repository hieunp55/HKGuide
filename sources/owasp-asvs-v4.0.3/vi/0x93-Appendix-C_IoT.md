# Phụ lục C: Các yêu cầu xác minh Internet of Things (Internet of Things Verification Requirements)

Chương này ban đầu nằm trong nhánh chính, nhưng với công việc mà nhóm OWASP IoT đã thực hiện, việc duy trì hai luồng khác nhau về cùng chủ đề này là không hợp lý. Đối với bản phát hành 4.0, chúng tôi chuyển chương này sang Phụ lục, và kêu gọi tất cả những ai cần nội dung này nên dùng [dự án OWASP IoT](https://owasp.org/www-project-internet-of-things/) chính thức.

## Mục tiêu kiểm soát (Control Objective)

Các thiết bị nhúng/IoT nên:

* Có cùng mức biện pháp kiểm soát an toàn bên trong thiết bị như trên máy chủ, bằng cách thực thi các biện pháp kiểm soát an toàn trong một môi trường tin cậy.
* Dữ liệu nhạy cảm lưu trên thiết bị nên được lưu một cách an toàn, dùng bộ lưu trữ được phần cứng hỗ trợ như secure element.
* Mọi dữ liệu nhạy cảm truyền đi từ thiết bị nên sử dụng transport layer security.

## Các yêu cầu xác minh an toàn (Security Verification Requirements)

| # | Mô tả | L1 | L2 | L3 | Since |
| --- | --- | --- | --- | -- | -- |
| **C.1** | Xác minh rằng các giao diện gỡ lỗi tầng ứng dụng như USB, UART và các biến thể nối tiếp khác bị vô hiệu hóa hoặc được bảo vệ bằng mật khẩu phức tạp. | ✓ | ✓ | ✓ | 4.0 |
| **C.2** | Xác minh rằng khóa mật mã và chứng chỉ là duy nhất cho từng thiết bị. | ✓ | ✓ | ✓ | 4.0 |
| **C.3** | Xác minh rằng các biện pháp bảo vệ bộ nhớ như ASLR và DEP được hệ điều hành nhúng/IoT bật, nếu áp dụng được. | ✓ | ✓ | ✓ | 4.0 |
| **C.4** | Xác minh rằng các giao diện gỡ lỗi trên chip như JTAG hoặc SWD bị vô hiệu hóa hoặc cơ chế bảo vệ sẵn có được bật và cấu hình phù hợp. | ✓ | ✓ | ✓ | 4.0 |
| **C.5** | Xác minh rằng thực thi tin cậy (trusted execution) được triển khai và bật, nếu SoC hoặc CPU của thiết bị hỗ trợ. | ✓ | ✓ | ✓ | 4.0 |
| **C.6** | Xác minh rằng dữ liệu nhạy cảm, khóa riêng và chứng chỉ được lưu trữ an toàn trong Secure Element, TPM, TEE (Trusted Execution Environment), hoặc được bảo vệ bằng mật mã mạnh. | ✓ | ✓ | ✓ | 4.0 |
| **C.7** | Xác minh rằng các ứng dụng firmware bảo vệ dữ liệu đang truyền (data-in-transit) bằng transport layer security. | ✓ | ✓ | ✓ | 4.0 |
| **C.8** | Xác minh rằng các ứng dụng firmware kiểm tra chữ ký số của các kết nối máy chủ. | ✓ | ✓ | ✓ | 4.0 |
| **C.9** | Xác minh rằng các kênh truyền thông không dây được xác thực hai chiều (mutual authentication). | ✓ | ✓ | ✓ | 4.0 |
| **C.10** | Xác minh rằng truyền thông không dây được gửi qua kênh được mã hóa.  | ✓ | ✓ | ✓ | 4.0 |
| **C.11** | Xác minh rằng mọi việc sử dụng các hàm C bị cấm đã được thay bằng các hàm an toàn tương đương phù hợp. | ✓ | ✓ | ✓ | 4.0 |
| **C.12** | Xác minh rằng mỗi firmware duy trì một bảng kê vật liệu phần mềm (software bill of materials) liệt kê các thành phần bên thứ ba, phiên bản và các lỗ hổng đã được công bố. | ✓ | ✓ | ✓ | 4.0 |
| **C.13** | Xác minh rằng toàn bộ mã, bao gồm tệp nhị phân, thư viện, framework của bên thứ ba, được rà soát để tìm thông tin xác thực được mã hóa cứng (backdoor). | ✓ | ✓ | ✓ | 4.0 |
| **C.14** | Xác minh rằng các thành phần ứng dụng và firmware không dễ bị OS Command Injection thông qua việc gọi các shell command wrapper, script, hoặc có biện pháp kiểm soát an toàn ngăn chặn OS Command Injection. | ✓ | ✓ | ✓ | 4.0 |
| **C.15** | Xác minh rằng các ứng dụng firmware ghim (pin) chữ ký số vào (các) máy chủ tin cậy. |  | ✓ | ✓ | 4.0 |
| **C.16** | Xác minh có các tính năng chống giả mạo vật lý (tamper resistance) và/hoặc phát hiện giả mạo (tamper detection). |  | ✓ | ✓ | 4.0 |
| **C.17** | Xác minh rằng mọi công nghệ bảo vệ sở hữu trí tuệ do nhà sản xuất chip cung cấp đều được bật. |  | ✓ | ✓ | 4.0 |
| **C.18** | Xác minh có các biện pháp kiểm soát an toàn nhằm cản trở việc dịch ngược firmware (ví dụ: loại bỏ các ký hiệu gỡ lỗi chi tiết). |  | ✓ | ✓ | 4.0 |
| **C.19** | Xác minh rằng thiết bị kiểm tra chữ ký của boot image trước khi nạp. |  | ✓ | ✓ | 4.0 |
| **C.20** | Xác minh rằng quy trình cập nhật firmware không dễ bị tấn công time-of-check so với time-of-use. |  | ✓ | ✓ | 4.0 |
| **C.21** | Xác minh rằng thiết bị dùng ký mã (code signing) và kiểm tra các tệp nâng cấp firmware trước khi cài đặt. |  | ✓ | ✓ | 4.0 |
| **C.22** | Xác minh rằng thiết bị không thể bị hạ cấp xuống các phiên bản cũ (anti-rollback) của firmware hợp lệ. |  | ✓ | ✓ | 4.0 |
| **C.23** | Xác minh việc sử dụng bộ sinh số giả ngẫu nhiên an toàn về mật mã (cryptographically secure pseudo-random number generator) trên thiết bị nhúng (ví dụ: dùng bộ sinh số ngẫu nhiên do chip cung cấp). |  | ✓ | ✓ | 4.0 |
| **C.24** | Xác minh rằng firmware có thể tự động cập nhật firmware theo lịch được định trước. |  | ✓ | ✓ | 4.0 |
| **C.25** | Xác minh rằng thiết bị xóa firmware và dữ liệu nhạy cảm khi phát hiện giả mạo hoặc nhận được thông điệp không hợp lệ. |  |  | ✓ | 4.0 |
| **C.26** | Xác minh rằng chỉ sử dụng các vi điều khiển (micro controller) hỗ trợ vô hiệu hóa giao diện gỡ lỗi (ví dụ: JTAG, SWD). |  |  | ✓ | 4.0 |
| **C.27** | Xác minh rằng chỉ sử dụng các vi điều khiển có khả năng bảo vệ đáng kể trước tấn công de-capping và tấn công kênh kề (side channel). |  |  | ✓ | 4.0 |
| **C.28** | Xác minh rằng các đường mạch (trace) nhạy cảm không lộ ra các lớp ngoài của bo mạch in (PCB). |  |  | ✓ | 4.0 |
| **C.29** | Xác minh rằng truyền thông giữa các chip được mã hóa (ví dụ: truyền thông giữa bo mạch chính và bo mạch con). |  |  | ✓ | 4.0 |
| **C.30** | Xác minh rằng thiết bị dùng ký mã (code signing) và kiểm tra mã trước khi thực thi. |  |  | ✓ | 4.0 |
| **C.31** | Xác minh rằng thông tin nhạy cảm giữ trong bộ nhớ được ghi đè bằng số 0 ngay khi không còn cần thiết. |  |  | ✓ | 4.0 |
| **C.32** | Xác minh rằng các ứng dụng firmware sử dụng kernel container để cô lập giữa các ứng dụng. |  |  | ✓ | 4.0 |
| **C.33** | Xác minh rằng các cờ biên dịch an toàn như -fPIE, -fstack-protector-all, -Wl,-z,noexecstack, -Wl,-z,noexecheap được cấu hình cho các bản build firmware. |  |  | ✓ | 4.0 |
| **C.34** | Xác minh rằng các vi điều khiển được cấu hình bảo vệ mã (nếu áp dụng được). |  |  | ✓ | 4.0 |

## Tài liệu tham khảo (References)

Để biết thêm thông tin, xem thêm:

* [OWASP Internet of Things Top 10](https://owasp.org/www-pdf-archive/OWASP-IoT-Top-10-2018-final.pdf)
* [OWASP Embedded Application Security Project](https://owasp.org/www-project-embedded-application-security/)
* [OWASP Internet of Things Project](https://owasp.org/www-project-internet-of-things/)
* [Trudy TCP Proxy Tool](https://github.com/praetorian-inc/trudy)
