# V1 Kiến trúc, Thiết kế và Mô hình hóa mối đe dọa

## Mục tiêu kiểm soát

Kiến trúc bảo mật gần như đã trở thành một nghệ thuật thất truyền ở nhiều tổ chức. Thời của kiến trúc sư doanh nghiệp đã qua trong kỷ nguyên DevSecOps. Lĩnh vực bảo mật ứng dụng phải bắt kịp và áp dụng các nguyên tắc bảo mật agile, đồng thời đưa các nguyên tắc kiến trúc bảo mật hàng đầu trở lại với những người làm phần mềm. Kiến trúc không phải là một bản triển khai, mà là cách tư duy về một vấn đề có thể có nhiều đáp án khác nhau, không có một đáp án "đúng" duy nhất. Quá thường xuyên, bảo mật bị coi là cứng nhắc và đòi hỏi lập trình viên phải sửa mã theo một cách cụ thể, trong khi lập trình viên có thể biết một cách giải quyết tốt hơn nhiều. Không có giải pháp đơn giản, duy nhất cho kiến trúc, và giả vờ rằng có là làm hại ngành kỹ thuật phần mềm.

Một bản triển khai cụ thể của ứng dụng web có khả năng được sửa đổi liên tục trong suốt vòng đời, nhưng kiến trúc tổng thể có khả năng hiếm khi thay đổi mà chỉ tiến hóa chậm. Kiến trúc bảo mật cũng giống như vậy: hôm nay chúng ta cần xác thực, ngày mai chúng ta vẫn cần xác thực, và năm năm nữa chúng ta vẫn cần. Nếu đưa ra các quyết định đúng đắn ngay từ hôm nay, chúng ta có thể tiết kiệm rất nhiều công sức, thời gian và tiền bạc khi lựa chọn và tái sử dụng các giải pháp tuân thủ kiến trúc. Ví dụ, một thập kỷ trước, xác thực đa yếu tố hiếm khi được triển khai.

Nếu lập trình viên đã đầu tư vào một mô hình nhà cung cấp danh tính an toàn duy nhất, chẳng hạn danh tính liên kết SAML, thì nhà cung cấp danh tính có thể được cập nhật để đáp ứng các yêu cầu mới như tuân thủ NIST 800-63 mà không làm thay đổi giao diện của ứng dụng gốc. Nếu nhiều ứng dụng dùng chung một kiến trúc bảo mật và do đó dùng chung thành phần đó, tất cả đều được hưởng lợi từ bản nâng cấp cùng một lúc. Tuy nhiên, SAML sẽ không phải lúc nào cũng là giải pháp xác thực tốt nhất hoặc phù hợp nhất - có thể cần thay bằng các giải pháp khác khi yêu cầu thay đổi. Những thay đổi như vậy hoặc phức tạp, tốn kém đến mức phải viết lại hoàn toàn, hoặc không thể thực hiện nếu không có kiến trúc bảo mật.

Trong chương này, ASVS bao quát các khía cạnh chính của mọi kiến trúc bảo mật vững chắc: tính sẵn sàng, tính bí mật, tính toàn vẹn xử lý, tính không thể chối bỏ và quyền riêng tư. Mỗi nguyên tắc bảo mật này phải được xây dựng sẵn và là bản chất vốn có của mọi ứng dụng. Điều then chốt là "dịch chuyển sang trái" (shift left), bắt đầu từ việc trang bị cho lập trình viên các danh sách kiểm tra lập trình an toàn, hướng dẫn và đào tạo, rồi đến lập trình và kiểm thử, xây dựng, triển khai, cấu hình và vận hành, và kết thúc bằng kiểm thử độc lập tiếp theo để bảo đảm mọi biện pháp kiểm soát bảo mật đều hiện diện và hoạt động. Bước cuối cùng từng là toàn bộ những gì cả ngành chúng ta làm, nhưng điều đó không còn đủ khi lập trình viên đưa mã lên môi trường production hàng chục hoặc hàng trăm lần mỗi ngày. Các chuyên gia bảo mật ứng dụng phải theo kịp các kỹ thuật agile, nghĩa là sử dụng công cụ của lập trình viên, học lập trình và làm việc cùng lập trình viên thay vì chỉ trích dự án nhiều tháng sau khi mọi người khác đã chuyển sang việc khác.

## V1.1 Vòng đời phát triển phần mềm an toàn

| # | Mô tả | L1 | L2 | L3 | CWE |
| :---: | :--- | :---: | :---:| :---: | :---: |
| **1.1.1** | Xác minh việc sử dụng vòng đời phát triển phần mềm an toàn, trong đó bảo mật được xem xét ở mọi giai đoạn phát triển. ([C1](https://owasp.org/www-project-proactive-controls/#div-numbering)) | | ✓ | ✓ | |
| **1.1.2** | Xác minh việc sử dụng mô hình hóa mối đe dọa cho mọi thay đổi thiết kế hoặc lập kế hoạch sprint nhằm xác định các mối đe dọa, lên kế hoạch cho các biện pháp đối phó, hỗ trợ các phản ứng rủi ro phù hợp và định hướng kiểm thử bảo mật. | | ✓ | ✓ | 1053 |
| **1.1.3** | Xác minh rằng mọi user story và tính năng đều chứa các ràng buộc bảo mật chức năng, chẳng hạn "Là người dùng, tôi có thể xem và chỉnh sửa hồ sơ của mình. Tôi không thể xem hoặc chỉnh sửa hồ sơ của bất kỳ ai khác" | | ✓ | ✓ | 1110 |
| **1.1.4** | Xác minh việc lập tài liệu và biện minh cho mọi ranh giới tin cậy, thành phần và luồng dữ liệu quan trọng của ứng dụng. | | ✓ | ✓ | 1059 |
| **1.1.5** | Xác minh việc định nghĩa và phân tích bảo mật kiến trúc cấp cao của ứng dụng và mọi dịch vụ từ xa được kết nối. ([C1](https://owasp.org/www-project-proactive-controls/#div-numbering)) | | ✓ | ✓ | 1059 |
| **1.1.6** | Xác minh việc triển khai các biện pháp kiểm soát bảo mật tập trung, đơn giản (tối giản thiết kế), đã được thẩm định, an toàn và có thể tái sử dụng để tránh các biện pháp kiểm soát bị trùng lặp, thiếu, kém hiệu quả hoặc không an toàn. ([C10](https://owasp.org/www-project-proactive-controls/#div-numbering)) | | ✓ | ✓ | 637 |
| **1.1.7** | Xác minh có sẵn danh sách kiểm tra lập trình an toàn, yêu cầu bảo mật, hướng dẫn hoặc chính sách cho tất cả lập trình viên và kiểm thử viên. | | ✓ | ✓ | 637 |

## V1.2 Kiến trúc xác thực

Khi thiết kế xác thực, việc có xác thực đa yếu tố mạnh dựa trên phần cứng sẽ không có ý nghĩa nếu kẻ tấn công có thể đặt lại tài khoản bằng cách gọi đến tổng đài và trả lời các câu hỏi thường gặp. Khi chứng minh danh tính, mọi đường dẫn xác thực phải có cùng mức độ mạnh.

| # | Mô tả | L1 | L2 | L3 | CWE |
| :---: | :--- | :---: | :---:| :---: | :---: |
| **1.2.1** | Xác minh việc sử dụng các tài khoản hệ điều hành đặc quyền thấp, duy nhất hoặc chuyên dụng cho mọi thành phần, dịch vụ và máy chủ của ứng dụng. ([C3](https://owasp.org/www-project-proactive-controls/#div-numbering)) | | ✓ | ✓ | 250 |
| **1.2.2** | Xác minh rằng việc giao tiếp giữa các thành phần ứng dụng, bao gồm API, middleware và các tầng dữ liệu, đều được xác thực. Các thành phần chỉ nên có đặc quyền tối thiểu cần thiết. ([C3](https://owasp.org/www-project-proactive-controls/#div-numbering)) | | ✓ | ✓ | 306 |
| **1.2.3** | Xác minh rằng ứng dụng sử dụng một cơ chế xác thực duy nhất đã được thẩm định, được biết là an toàn, có thể mở rộng để bao gồm xác thực mạnh, và có đủ ghi nhật ký và giám sát để phát hiện hành vi lạm dụng hoặc xâm phạm tài khoản. | | ✓ | ✓ | 306 |
| **1.2.4** | Xác minh rằng mọi đường dẫn xác thực và API quản lý danh tính đều triển khai biện pháp kiểm soát xác thực có độ mạnh nhất quán, sao cho không có phương án thay thế yếu hơn so với mức rủi ro của ứng dụng. | | ✓ | ✓ | 306 |

## V1.3 Kiến trúc quản lý phiên

Đây là phần giữ chỗ cho các yêu cầu kiến trúc trong tương lai.

## V1.4 Kiến trúc kiểm soát truy cập

| # | Mô tả | L1 | L2 | L3 | CWE |
| :---: | :--- | :---: | :---:| :---: | :---: |
| **1.4.1** | Xác minh rằng các điểm thực thi đáng tin cậy, chẳng hạn cổng kiểm soát truy cập, máy chủ và hàm serverless, thực thi việc kiểm soát truy cập. Không bao giờ thực thi kiểm soát truy cập ở phía client. | | ✓ | ✓ | 602 |
| **1.4.2** | [ĐÃ XÓA, KHÔNG THỂ HÀNH ĐỘNG] | | | | |
| **1.4.3** | [ĐÃ XÓA, TRÙNG VỚI 4.1.3] | | | | |
| **1.4.4** | Xác minh ứng dụng sử dụng một cơ chế kiểm soát truy cập duy nhất và đã được thẩm định kỹ để truy cập dữ liệu và tài nguyên được bảo vệ. Mọi yêu cầu phải đi qua cơ chế duy nhất này để tránh sao chép - dán hoặc các đường dẫn thay thế không an toàn. ([C7](https://owasp.org/www-project-proactive-controls/#div-numbering)) | | ✓ | ✓ | 284 |
| **1.4.5** | Xác minh rằng kiểm soát truy cập dựa trên thuộc tính hoặc tính năng được sử dụng, theo đó mã kiểm tra quyền của người dùng đối với một tính năng/mục dữ liệu thay vì chỉ kiểm tra vai trò của họ. Quyền vẫn nên được cấp phát thông qua vai trò. ([C7](https://owasp.org/www-project-proactive-controls/#div-numbering)) | | ✓ | ✓ | 275 |

## V1.5 Kiến trúc đầu vào và đầu ra

Ở phiên bản 4.0, chúng tôi đã không còn dùng thuật ngữ "phía máy chủ" (server-side) như một thuật ngữ mang nặng ý nghĩa về ranh giới tin cậy. Ranh giới tin cậy vẫn là mối quan tâm - việc đưa ra quyết định trên trình duyệt hoặc thiết bị client không đáng tin cậy có thể bị vượt qua. Tuy nhiên, trong các mô hình triển khai kiến trúc phổ biến hiện nay, điểm thực thi sự tin cậy đã thay đổi đáng kể. Do đó, khi thuật ngữ "tầng dịch vụ đáng tin cậy" (trusted service layer) được dùng trong ASVS, chúng tôi muốn nói đến bất kỳ điểm thực thi đáng tin cậy nào, bất kể vị trí, chẳng hạn microservice, API serverless, phía máy chủ, API đáng tin cậy trên thiết bị client có secure boot, API của đối tác hoặc bên ngoài, v.v.

Thuật ngữ "client không đáng tin cậy" ở đây chỉ các công nghệ phía client hiển thị tầng trình bày, thường được gọi là các công nghệ 'front-end'. Thuật ngữ "tuần tự hóa" (serialization) ở đây không chỉ việc gửi dữ liệu qua đường truyền như một mảng giá trị hoặc nhận và đọc một cấu trúc JSON, mà còn bao gồm việc truyền các đối tượng phức tạp có thể chứa logic.

| # | Mô tả | L1 | L2 | L3 | CWE |
| :---: | :--- | :---: | :---:| :---: | :---: |
| **1.5.1** | Xác minh rằng các yêu cầu về đầu vào và đầu ra định nghĩa rõ cách xử lý dữ liệu dựa trên loại, nội dung và các luật, quy định áp dụng cũng như tuân thủ chính sách khác. | | ✓ | ✓ | 1029 |
| **1.5.2** | Xác minh rằng tuần tự hóa không được sử dụng khi giao tiếp với các client không đáng tin cậy. Nếu không thể, hãy bảo đảm áp dụng các biện pháp kiểm soát tính toàn vẹn phù hợp (và có thể cả mã hóa nếu gửi dữ liệu nhạy cảm) để ngăn các cuộc tấn công giải tuần tự hóa, bao gồm chèn đối tượng (object injection). | | ✓ | ✓ | 502 |
| **1.5.3** | Xác minh rằng việc kiểm tra tính hợp lệ của đầu vào được thực thi trên tầng dịch vụ đáng tin cậy. ([C5](https://owasp.org/www-project-proactive-controls/#div-numbering)) | | ✓ | ✓ | 602 |
| **1.5.4** | Xác minh rằng việc mã hóa đầu ra diễn ra gần hoặc bởi trình thông dịch mà đầu ra đó dành cho. ([C4](https://owasp.org/www-project-proactive-controls/#div-numbering)) | | ✓ | ✓ | 116 |

## V1.6 Kiến trúc mật mã

Ứng dụng cần được thiết kế với kiến trúc mật mã mạnh để bảo vệ tài sản dữ liệu theo phân loại của chúng. Mã hóa mọi thứ là lãng phí, không mã hóa gì là cẩu thả về mặt pháp lý. Cần tìm sự cân bằng, thường là trong giai đoạn kiến trúc hoặc thiết kế cấp cao, các sprint thiết kế hoặc architectural spike. Thiết kế mật mã theo kiểu vừa làm vừa nghĩ hoặc bổ sung về sau chắc chắn sẽ tốn kém hơn nhiều để triển khai an toàn so với việc xây dựng sẵn ngay từ đầu.

Các yêu cầu kiến trúc là yếu tố nội tại của toàn bộ cơ sở mã, do đó khó kiểm thử đơn vị hoặc kiểm thử tích hợp. Các yêu cầu kiến trúc cần được cân nhắc trong các tiêu chuẩn lập trình, xuyên suốt giai đoạn lập trình, và cần được xem xét trong các buổi đánh giá kiến trúc bảo mật, đánh giá chéo hoặc đánh giá mã, hoặc các buổi retrospective.

| # | Mô tả | L1 | L2 | L3 | CWE |
| :---: | :--- | :---: | :---:| :---: | :---: |
| **1.6.1** | Xác minh rằng có chính sách rõ ràng về quản lý khóa mật mã và vòng đời khóa mật mã tuân theo một tiêu chuẩn quản lý khóa như NIST SP 800-57. | | ✓ | ✓ | 320 |
| **1.6.2** | Xác minh rằng các bên sử dụng dịch vụ mật mã bảo vệ vật liệu khóa và các bí mật khác bằng cách dùng kho khóa (key vault) hoặc các giải pháp thay thế dựa trên API. | | ✓ | ✓ | 320 |
| **1.6.3** | Xác minh rằng mọi khóa và mật khẩu đều có thể thay thế được và là một phần của quy trình được định nghĩa rõ để mã hóa lại dữ liệu nhạy cảm. | | ✓ | ✓ | 320 |
| **1.6.4** | Xác minh rằng kiến trúc coi các bí mật phía client--chẳng hạn khóa đối xứng, mật khẩu hoặc token API--là không an toàn và không bao giờ dùng chúng để bảo vệ hoặc truy cập dữ liệu nhạy cảm. | | ✓ | ✓ | 320 |

## V1.7 Kiến trúc lỗi, ghi nhật ký và kiểm toán

| # | Mô tả | L1 | L2 | L3 | CWE |
| :---: | :--- | :---: | :---:| :---: | :---: |
| **1.7.1** | Xác minh rằng một định dạng và cách tiếp cận ghi nhật ký chung được sử dụng trên toàn hệ thống. ([C9](https://owasp.org/www-project-proactive-controls/#div-numbering)) | | ✓ | ✓ | 1009 |
| **1.7.2** | Xác minh rằng nhật ký được truyền một cách an toàn đến một hệ thống, tốt nhất là hệ thống từ xa, để phân tích, phát hiện, cảnh báo và báo cáo leo thang. ([C9](https://owasp.org/www-project-proactive-controls/#div-numbering)) | | ✓ | ✓ | |

## V1.8 Kiến trúc bảo vệ dữ liệu và quyền riêng tư

| # | Mô tả | L1 | L2 | L3 | CWE |
| :---: | :--- | :---: | :---:| :---: | :---: |
| **1.8.1** | Xác minh rằng mọi dữ liệu nhạy cảm đều được xác định và phân loại theo các mức bảo vệ. | | ✓ | ✓ | |
| **1.8.2** | Xác minh rằng mọi mức bảo vệ đều có một bộ yêu cầu bảo vệ đi kèm, chẳng hạn yêu cầu mã hóa, yêu cầu toàn vẹn, lưu giữ, quyền riêng tư và các yêu cầu bảo mật khác, và các yêu cầu này được áp dụng trong kiến trúc. | | ✓ | ✓ | |

## V1.9 Kiến trúc truyền thông

| # | Mô tả | L1 | L2 | L3 | CWE |
| :---: | :--- | :---: | :---:| :---: | :---: |
| **1.9.1** | Xác minh ứng dụng mã hóa việc truyền thông giữa các thành phần, đặc biệt khi các thành phần này nằm trong các container, hệ thống, địa điểm hoặc nhà cung cấp đám mây khác nhau. ([C3](https://owasp.org/www-project-proactive-controls/#div-numbering)) | | ✓ | ✓ | 319 |
| **1.9.2** | Xác minh rằng các thành phần ứng dụng kiểm tra tính xác thực của mỗi phía trong một liên kết truyền thông để ngăn các cuộc tấn công kẻ đứng giữa (person-in-the-middle). Ví dụ, các thành phần ứng dụng nên kiểm tra chứng chỉ TLS và chuỗi chứng chỉ. | | ✓ | ✓ | 295 |

## V1.10 Kiến trúc phần mềm độc hại

| # | Mô tả | L1 | L2 | L3 | CWE |
| :---: | :--- | :---: | :---:| :---: | :---: |
| **1.10.1** | Xác minh rằng hệ thống kiểm soát mã nguồn đang được sử dụng, với các quy trình bảo đảm mỗi lần check-in đều đi kèm các issue hoặc phiếu thay đổi. Hệ thống kiểm soát mã nguồn nên có kiểm soát truy cập và người dùng có thể định danh để cho phép truy vết mọi thay đổi. | | ✓ | ✓ | 284 |

## V1.11 Kiến trúc logic nghiệp vụ

| # | Mô tả | L1 | L2 | L3 | CWE |
| :---: | :--- | :---: | :---:| :---: | :---: |
| **1.11.1** | Xác minh việc định nghĩa và lập tài liệu mọi thành phần ứng dụng theo các chức năng nghiệp vụ hoặc bảo mật mà chúng cung cấp. | | ✓ | ✓ | 1059 |
| **1.11.2** | Xác minh rằng mọi luồng logic nghiệp vụ có giá trị cao, bao gồm xác thực, quản lý phiên và kiểm soát truy cập, không dùng chung trạng thái chưa được đồng bộ hóa. | | ✓ | ✓ | 362 |
| **1.11.3** | Xác minh rằng mọi luồng logic nghiệp vụ có giá trị cao, bao gồm xác thực, quản lý phiên và kiểm soát truy cập, đều an toàn luồng (thread safe) và chống được các điều kiện tranh chấp thời điểm kiểm tra - thời điểm sử dụng (time-of-check và time-of-use). | | | ✓ | 367 |

## V1.12 Kiến trúc tải tệp lên an toàn

| # | Mô tả | L1 | L2 | L3 | CWE |
| :---: | :--- | :---: | :---:| :---: | :---: |
| **1.12.1** | [ĐÃ XÓA, TRÙNG VỚI 12.4.1] | | | | |
| **1.12.2** | Xác minh rằng các tệp do người dùng tải lên - nếu cần hiển thị hoặc tải xuống từ ứng dụng - được phân phối bằng tải xuống dạng octet stream, hoặc từ một tên miền không liên quan, chẳng hạn một bucket lưu trữ tệp trên đám mây. Triển khai Chính sách bảo mật nội dung (CSP) phù hợp để giảm rủi ro từ các vector XSS hoặc các cuộc tấn công khác từ tệp được tải lên. | | ✓ | ✓ | 646 |

## V1.13 Kiến trúc API

Đây là phần giữ chỗ cho các yêu cầu kiến trúc trong tương lai.

## V1.14 Kiến trúc cấu hình

| # | Mô tả | L1 | L2 | L3 | CWE |
| :---: | :--- | :---: | :---:| :---: | :---: |
| **1.14.1** | Xác minh việc phân tách các thành phần có mức tin cậy khác nhau thông qua các biện pháp kiểm soát bảo mật được định nghĩa rõ, quy tắc tường lửa, API gateway, reverse proxy, nhóm bảo mật trên đám mây hoặc các cơ chế tương tự. | | ✓ | ✓ | 923 |
| **1.14.2** | Xác minh rằng chữ ký nhị phân, kết nối tin cậy và các điểm cuối đã được xác minh được sử dụng để triển khai các tệp nhị phân đến các thiết bị từ xa. | | ✓ | ✓ | 494 |
| **1.14.3** | Xác minh rằng pipeline build cảnh báo về các thành phần lỗi thời hoặc không an toàn và thực hiện các hành động phù hợp. | | ✓ | ✓ | 1104 |
| **1.14.4** | Xác minh rằng pipeline build chứa một bước build để tự động xây dựng và xác minh việc triển khai an toàn của ứng dụng, đặc biệt nếu hạ tầng ứng dụng được định nghĩa bằng phần mềm, chẳng hạn các script build môi trường đám mây. | | ✓ | ✓ | |
| **1.14.5** | Xác minh rằng các bản triển khai ứng dụng thực hiện đầy đủ việc sandbox, container hóa và/hoặc cô lập ở mức mạng để làm chậm và ngăn cản kẻ tấn công tấn công các ứng dụng khác, đặc biệt khi chúng thực hiện các hành động nhạy cảm hoặc nguy hiểm như giải tuần tự hóa. ([C5](https://owasp.org/www-project-proactive-controls/#div-numbering)) | | ✓ | ✓ | 265 |
| **1.14.6** | Xác minh ứng dụng không sử dụng các công nghệ phía client không được hỗ trợ, không an toàn hoặc đã lỗi thời như plugin NSAPI, Flash, Shockwave, ActiveX, Silverlight, NACL hoặc Java applet phía client. | | ✓ | ✓ | 477 |

## Tài liệu tham khảo

Để biết thêm thông tin, xem thêm:

* [OWASP Threat Modeling Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Threat_Modeling_Cheat_Sheet.html)
* [OWASP Attack Surface Analysis Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Attack_Surface_Analysis_Cheat_Sheet.html)
* [OWASP Threat modeling](https://owasp.org/www-community/Application_Threat_Modeling)
* [OWASP Software Assurance Maturity Model Project](https://owasp.org/www-project-samm/)
* [Microsoft SDL](https://www.microsoft.com/en-us/sdl/)
* [NIST SP 800-57](https://csrc.nist.gov/publications/detail/sp/800-57-part-1/rev-5/final)
