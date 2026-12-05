# V10 Mã độc

## Mục tiêu kiểm soát

Bảo đảm rằng mã nguồn đáp ứng các yêu cầu cấp cao sau:

* Hoạt động độc hại được xử lý một cách an toàn và đúng đắn để không ảnh hưởng đến phần còn lại của ứng dụng.
* Không có bom hẹn giờ (time bomb) hoặc các cuộc tấn công dựa trên thời gian khác.
* Không "phone home" (gọi về) các đích đến độc hại hoặc trái phép.
* Không có cửa hậu (back door), Easter egg, tấn công salami, rootkit, hoặc mã trái phép có thể bị kẻ tấn công điều khiển.

Việc tìm mã độc là chứng minh một mệnh đề phủ định, điều không thể kiểm chứng hoàn toàn. Cần nỗ lực hết sức để bảo đảm mã không chứa mã độc vốn có hoặc chức năng không mong muốn.

## V10.1 Tính toàn vẹn của mã

Biện pháp phòng thủ tốt nhất chống mã độc là "tin tưởng, nhưng phải kiểm chứng". Đưa mã trái phép hoặc mã độc vào mã nguồn thường là hành vi phạm tội ở nhiều khu vực pháp lý. Các chính sách và quy trình nên nêu rõ các chế tài đối với mã độc.

Các lập trình viên trưởng nên thường xuyên rà soát các lần check-in mã, đặc biệt là những lần có thể truy cập các hàm về thời gian, I/O hoặc mạng.

| # | Mô tả | L1 | L2 | L3 | CWE |
| :---: | :--- | :---: | :---:| :---: | :---: |
| **10.1.1** | Xác minh đang sử dụng một công cụ phân tích mã có thể phát hiện mã có khả năng độc hại, chẳng hạn các hàm thời gian, thao tác tệp không an toàn và kết nối mạng. | | | ✓ | 749 |

## V10.2 Tìm kiếm mã độc

Mã độc cực kỳ hiếm và khó phát hiện. Việc rà soát mã thủ công từng dòng có thể hỗ trợ tìm bom logic, nhưng ngay cả người rà soát mã giàu kinh nghiệm nhất cũng khó tìm ra mã độc dù biết rằng nó tồn tại.

Không thể tuân thủ phần này nếu không có quyền truy cập đầy đủ vào mã nguồn, bao gồm cả các thư viện của bên thứ ba.

| # | Mô tả | L1 | L2 | L3 | CWE |
| :---: | :--- | :---: | :---:| :---: | :---: |
| **10.2.1** | Xác minh mã nguồn ứng dụng và các thư viện của bên thứ ba không chứa khả năng phone home hoặc thu thập dữ liệu trái phép. Khi chức năng như vậy tồn tại, phải xin phép người dùng cho nó hoạt động trước khi thu thập bất kỳ dữ liệu nào. | | ✓ | ✓ | 359 |
| **10.2.2** | Xác minh ứng dụng không yêu cầu các quyền không cần thiết hoặc quá mức đối với các tính năng hoặc cảm biến liên quan đến quyền riêng tư, chẳng hạn danh bạ, camera, micrô hoặc vị trí. | | ✓ | ✓ | 272 |
| **10.2.3** | Xác minh mã nguồn ứng dụng và các thư viện của bên thứ ba không chứa cửa hậu, chẳng hạn các tài khoản hoặc khóa được mã hóa cứng (hard-coded) hoặc bổ sung không được tài liệu hóa, làm rối mã (code obfuscation), các khối nhị phân không được tài liệu hóa, rootkit, hoặc chống gỡ lỗi, các tính năng gỡ lỗi không an toàn, hoặc các chức năng lỗi thời, không an toàn hoặc ẩn khác có thể bị lợi dụng với mục đích xấu nếu bị phát hiện. | | | ✓ | 507 |
| **10.2.4** | Xác minh mã nguồn ứng dụng và các thư viện của bên thứ ba không chứa bom hẹn giờ bằng cách tìm kiếm các hàm liên quan đến ngày và giờ. | | | ✓ | 511 |
| **10.2.5** | Xác minh mã nguồn ứng dụng và các thư viện của bên thứ ba không chứa mã độc, chẳng hạn tấn công salami, vượt qua logic (logic bypass) hoặc bom logic (logic bomb). | | | ✓ | 511 |
| **10.2.6** | Xác minh mã nguồn ứng dụng và các thư viện của bên thứ ba không chứa Easter egg hoặc bất kỳ chức năng có khả năng không mong muốn nào khác. | | | ✓ | 507 |

## V10.3 Tính toàn vẹn của ứng dụng

Sau khi ứng dụng được triển khai, mã độc vẫn có thể bị chèn vào. Ứng dụng cần tự bảo vệ trước các cuộc tấn công phổ biến, chẳng hạn thực thi mã không được ký từ các nguồn không đáng tin cậy và chiếm quyền tên miền phụ (subdomain takeover).

Việc tuân thủ phần này có khả năng mang tính vận hành và liên tục.

| # | Mô tả | L1 | L2 | L3 | CWE |
| :---: | :--- | :---: | :---:| :---: | :---: |
| **10.3.1** | Xác minh rằng nếu ứng dụng có tính năng tự động cập nhật ở máy khách hoặc máy chủ, các bản cập nhật phải được lấy qua kênh an toàn và được ký số. Mã cập nhật phải xác thực chữ ký số của bản cập nhật trước khi cài đặt hoặc thực thi bản cập nhật. | ✓ | ✓ | ✓ | 16 |
| **10.3.2** | Xác minh ứng dụng áp dụng các biện pháp bảo vệ tính toàn vẹn, chẳng hạn ký mã (code signing) hoặc subresource integrity. Ứng dụng không được tải hoặc thực thi mã từ các nguồn không đáng tin cậy, chẳng hạn tải các include, module, plugin, mã hoặc thư viện từ các nguồn không đáng tin cậy hoặc từ Internet. | ✓ | ✓ | ✓ | 353 |
| **10.3.3** | Xác minh ứng dụng có biện pháp bảo vệ khỏi chiếm quyền tên miền phụ nếu ứng dụng dựa vào các bản ghi DNS hoặc tên miền phụ DNS, chẳng hạn tên miền đã hết hạn, con trỏ DNS hoặc CNAME lỗi thời, các dự án đã hết hạn trên kho mã nguồn công khai, hoặc các API đám mây tạm thời, hàm serverless, hoặc storage bucket (*autogen-bucket-id*.cloud.example.com) hay tương tự. Các biện pháp bảo vệ có thể bao gồm việc bảo đảm các tên DNS mà ứng dụng sử dụng được kiểm tra định kỳ về việc hết hạn hoặc thay đổi. | ✓ | ✓ | ✓ | 350 |

## Tài liệu tham khảo

* [Hostile Subdomain Takeover, Detectify Labs](https://labs.detectify.com/2014/10/21/hostile-subdomain-takeover-using-herokugithubdesk-more/)
* [Hijacking of abandoned subdomains part 2, Detectify Labs](https://labs.detectify.com/2014/12/08/hijacking-of-abandoned-subdomains-part-2/)
