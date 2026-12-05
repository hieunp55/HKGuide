# V12 Tệp và Tài nguyên

## Mục tiêu kiểm soát

Bảo đảm rằng một ứng dụng được xác minh đáp ứng các yêu cầu cấp cao sau:

* Dữ liệu tệp không đáng tin cậy phải được xử lý phù hợp và an toàn.
* Dữ liệu tệp không đáng tin cậy có nguồn gốc từ các nguồn không đáng tin cậy phải được lưu trữ bên ngoài web root và với quyền hạn bị giới hạn.

## V12.1 Tải tệp lên

Mặc dù zip bomb hoàn toàn có thể kiểm thử bằng các kỹ thuật kiểm thử xâm nhập, chúng được xếp từ L2 trở lên để khuyến khích việc cân nhắc trong thiết kế và phát triển cùng với kiểm thử thủ công cẩn thận, đồng thời tránh việc kiểm thử xâm nhập tự động hoặc thủ công thiếu kỹ năng gây ra tình trạng từ chối dịch vụ.

| # | Mô tả | L1 | L2 | L3 | CWE |
| :---: | :--- | :---: | :---:| :---: | :---: |
| **12.1.1** | Xác minh ứng dụng không chấp nhận các tệp lớn có thể làm đầy bộ nhớ lưu trữ hoặc gây ra từ chối dịch vụ. | ✓ | ✓ | ✓ | 400 |
| **12.1.2** | Xác minh ứng dụng kiểm tra các tệp nén (ví dụ zip, gz, docx, odt) đối chiếu với dung lượng tối đa cho phép sau giải nén và số lượng tệp tối đa trước khi giải nén tệp. | | ✓ | ✓ | 409 |
| **12.1.3** | Xác minh rằng hạn ngạch dung lượng tệp và số lượng tệp tối đa cho mỗi người dùng được thực thi để bảo đảm một người dùng đơn lẻ không thể làm đầy bộ nhớ lưu trữ bằng quá nhiều tệp hoặc các tệp quá lớn. | | ✓ | ✓ | 770 |

## V12.2 Tính toàn vẹn của tệp

| # | Mô tả | L1 | L2 | L3 | CWE |
| :---: | :--- | :---: | :---:| :---: | :---: |
| **12.2.1** | Xác minh rằng các tệp có nguồn gốc từ các nguồn không đáng tin cậy được kiểm tra hợp lệ là đúng loại mong đợi dựa trên nội dung của tệp. | | ✓ | ✓ | 434 |

## V12.3 Thực thi tệp

| # | Mô tả | L1 | L2 | L3 | CWE |
| :---: | :--- | :---: | :---:| :---: | :---: |
| **12.3.1** | Xác minh rằng siêu dữ liệu tên tệp do người dùng gửi không được hệ thống tệp của hệ thống hoặc framework sử dụng trực tiếp và một API URL được sử dụng để bảo vệ chống path traversal. | ✓ | ✓ | ✓ | 22 |
| **12.3.2** | Xác minh rằng siêu dữ liệu tên tệp do người dùng gửi được kiểm tra hợp lệ hoặc bị bỏ qua để ngăn chặn việc tiết lộ, tạo, cập nhật hoặc xóa các tệp cục bộ (LFI). | ✓ | ✓ | ✓ | 73 |
| **12.3.3** | Xác minh rằng siêu dữ liệu tên tệp do người dùng gửi được kiểm tra hợp lệ hoặc bị bỏ qua để ngăn chặn việc tiết lộ hoặc thực thi các tệp từ xa thông qua các cuộc tấn công Remote File Inclusion (RFI) hoặc Server-side Request Forgery (SSRF). | ✓ | ✓ | ✓ | 98 |
| **12.3.4** | Xác minh rằng ứng dụng bảo vệ chống Reflective File Download (RFD) bằng cách kiểm tra hợp lệ hoặc bỏ qua các tên tệp do người dùng gửi trong JSON, JSONP hoặc tham số URL, tiêu đề phản hồi Content-Type phải được đặt là text/plain, và tiêu đề Content-Disposition phải có tên tệp cố định. | ✓ | ✓ | ✓ | 641 |
| **12.3.5** | Xác minh rằng siêu dữ liệu tệp không đáng tin cậy không được sử dụng trực tiếp với API hoặc thư viện hệ thống, để bảo vệ chống OS command injection. | ✓ | ✓ | ✓ | 78 |
| **12.3.6** | Xác minh rằng ứng dụng không nhúng và thực thi chức năng từ các nguồn không đáng tin cậy, chẳng hạn mạng phân phối nội dung (CDN) chưa được xác minh, thư viện JavaScript, thư viện node npm, hoặc DLL phía máy chủ. | | ✓ | ✓ | 829 |

## V12.4 Lưu trữ tệp

| # | Mô tả | L1 | L2 | L3 | CWE |
| :---: | :--- | :---: | :---:| :---: | :---: |
| **12.4.1** | Xác minh rằng các tệp có nguồn gốc từ các nguồn không đáng tin cậy được lưu trữ bên ngoài web root, với quyền hạn bị giới hạn. | ✓ | ✓ | ✓ | 552 |
| **12.4.2** | Xác minh rằng các tệp có nguồn gốc từ các nguồn không đáng tin cậy được quét bằng phần mềm diệt virus để ngăn chặn việc tải lên và phân phối nội dung độc hại đã biết. | ✓ | ✓ | ✓ | 509 |

## V12.5 Tải tệp xuống

| # | Mô tả | L1 | L2 | L3 | CWE |
| :---: | :--- | :---: | :---:| :---: | :---: |
| **12.5.1** | Xác minh rằng tầng web được cấu hình để chỉ phục vụ các tệp có phần mở rộng cụ thể nhằm ngăn chặn rò rỉ thông tin và mã nguồn ngoài ý muốn. Ví dụ, các tệp sao lưu (ví dụ .bak), tệp làm việc tạm thời (ví dụ .swp), tệp nén (.zip, .tar.gz, v.v.) và các phần mở rộng khác thường được trình soạn thảo sử dụng phải bị chặn trừ khi cần thiết. | ✓ | ✓ | ✓ | 552 |
| **12.5.2** | Xác minh rằng các yêu cầu trực tiếp đến các tệp đã tải lên sẽ không bao giờ được thực thi như nội dung HTML/JavaScript. | ✓ | ✓ | ✓ | 434 |

## V12.6 Bảo vệ chống SSRF

| # | Mô tả | L1 | L2 | L3 | CWE |
| :---: | :--- | :---: | :---:| :---: | :---: |
| **12.6.1** | Xác minh rằng máy chủ web hoặc máy chủ ứng dụng được cấu hình với danh sách cho phép (allow list) các tài nguyên hoặc hệ thống mà máy chủ có thể gửi yêu cầu tới hoặc tải dữ liệu/tệp từ đó. | ✓ | ✓ | ✓ | 918 |

## Tài liệu tham khảo

Để biết thêm thông tin, xem thêm:

* [File Extension Handling for Sensitive Information](https://owasp.org/www-community/vulnerabilities/Unrestricted_File_Upload)
* [Reflective file download by Oren Hafif](https://www.trustwave.com/Resources/SpiderLabs-Blog/Reflected-File-Download---A-New-Web-Attack-Vector/)
* [OWASP Third Party JavaScript Management Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Third_Party_Javascript_Management_Cheat_Sheet.html)
