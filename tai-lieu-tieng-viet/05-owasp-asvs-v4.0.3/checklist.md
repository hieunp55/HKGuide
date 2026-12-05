# Checklist OWASP ASVS 4.0.3

Bản tiếng Việt không chính thức, phái sinh từ [OWASP ASVS v4.0.3](https://github.com/OWASP/ASVS/tree/v4.0.3/4.0/en). © 2008–2021 The OWASP Foundation. [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0/).

Chọn mức đánh giá và lưu kết quả, bằng chứng, người đánh giá cho từng mã; nếu không áp dụng, ghi lý do. ✓ = bắt buộc; o = khuyến nghị; — = ô trống trong nguồn. Giữ nguyên điều kiện riêng tại từng mức. Phụ lục C là phần IoT riêng, không cộng vào V1–V14.

## V1 Kiến trúc, Thiết kế và Mô hình hóa mối đe dọa

- [ ] **1.1.1** Xác minh việc sử dụng vòng đời phát triển phần mềm an toàn, trong đó bảo mật được xem xét ở mọi giai đoạn phát triển. ([C1](https://owasp.org/www-project-proactive-controls/#div-numbering))  
  L1: — · L2: ✓ · L3: ✓ · CWE: —

- [ ] **1.1.2** Xác minh việc sử dụng mô hình hóa mối đe dọa cho mọi thay đổi thiết kế hoặc lập kế hoạch sprint nhằm xác định các mối đe dọa, lên kế hoạch cho các biện pháp đối phó, hỗ trợ các phản ứng rủi ro phù hợp và định hướng kiểm thử bảo mật.  
  L1: — · L2: ✓ · L3: ✓ · CWE: 1053

- [ ] **1.1.3** Xác minh rằng mọi user story và tính năng đều chứa các ràng buộc bảo mật chức năng, chẳng hạn "Là người dùng, tôi có thể xem và chỉnh sửa hồ sơ của mình. Tôi không thể xem hoặc chỉnh sửa hồ sơ của bất kỳ ai khác"  
  L1: — · L2: ✓ · L3: ✓ · CWE: 1110

- [ ] **1.1.4** Xác minh việc lập tài liệu và biện minh cho mọi ranh giới tin cậy, thành phần và luồng dữ liệu quan trọng của ứng dụng.  
  L1: — · L2: ✓ · L3: ✓ · CWE: 1059

- [ ] **1.1.5** Xác minh việc định nghĩa và phân tích bảo mật kiến trúc cấp cao của ứng dụng và mọi dịch vụ từ xa được kết nối. ([C1](https://owasp.org/www-project-proactive-controls/#div-numbering))  
  L1: — · L2: ✓ · L3: ✓ · CWE: 1059

- [ ] **1.1.6** Xác minh việc triển khai các biện pháp kiểm soát bảo mật tập trung, đơn giản (tối giản thiết kế), đã được thẩm định, an toàn và có thể tái sử dụng để tránh các biện pháp kiểm soát bị trùng lặp, thiếu, kém hiệu quả hoặc không an toàn. ([C10](https://owasp.org/www-project-proactive-controls/#div-numbering))  
  L1: — · L2: ✓ · L3: ✓ · CWE: 637

- [ ] **1.1.7** Xác minh có sẵn danh sách kiểm tra lập trình an toàn, yêu cầu bảo mật, hướng dẫn hoặc chính sách cho tất cả lập trình viên và kiểm thử viên.  
  L1: — · L2: ✓ · L3: ✓ · CWE: 637

- [ ] **1.2.1** Xác minh việc sử dụng các tài khoản hệ điều hành đặc quyền thấp, duy nhất hoặc chuyên dụng cho mọi thành phần, dịch vụ và máy chủ của ứng dụng. ([C3](https://owasp.org/www-project-proactive-controls/#div-numbering))  
  L1: — · L2: ✓ · L3: ✓ · CWE: 250

- [ ] **1.2.2** Xác minh rằng việc giao tiếp giữa các thành phần ứng dụng, bao gồm API, middleware và các tầng dữ liệu, đều được xác thực. Các thành phần chỉ nên có đặc quyền tối thiểu cần thiết. ([C3](https://owasp.org/www-project-proactive-controls/#div-numbering))  
  L1: — · L2: ✓ · L3: ✓ · CWE: 306

- [ ] **1.2.3** Xác minh rằng ứng dụng sử dụng một cơ chế xác thực duy nhất đã được thẩm định, được biết là an toàn, có thể mở rộng để bao gồm xác thực mạnh, và có đủ ghi nhật ký và giám sát để phát hiện hành vi lạm dụng hoặc xâm phạm tài khoản.  
  L1: — · L2: ✓ · L3: ✓ · CWE: 306

- [ ] **1.2.4** Xác minh rằng mọi đường dẫn xác thực và API quản lý danh tính đều triển khai biện pháp kiểm soát xác thực có độ mạnh nhất quán, sao cho không có phương án thay thế yếu hơn so với mức rủi ro của ứng dụng.  
  L1: — · L2: ✓ · L3: ✓ · CWE: 306

- [ ] **1.4.1** Xác minh rằng các điểm thực thi đáng tin cậy, chẳng hạn cổng kiểm soát truy cập, máy chủ và hàm serverless, thực thi việc kiểm soát truy cập. Không bao giờ thực thi kiểm soát truy cập ở phía client.  
  L1: — · L2: ✓ · L3: ✓ · CWE: 602

- [ ] **1.4.4** Xác minh ứng dụng sử dụng một cơ chế kiểm soát truy cập duy nhất và đã được thẩm định kỹ để truy cập dữ liệu và tài nguyên được bảo vệ. Mọi yêu cầu phải đi qua cơ chế duy nhất này để tránh sao chép - dán hoặc các đường dẫn thay thế không an toàn. ([C7](https://owasp.org/www-project-proactive-controls/#div-numbering))  
  L1: — · L2: ✓ · L3: ✓ · CWE: 284

- [ ] **1.4.5** Xác minh rằng kiểm soát truy cập dựa trên thuộc tính hoặc tính năng được sử dụng, theo đó mã kiểm tra quyền của người dùng đối với một tính năng/mục dữ liệu thay vì chỉ kiểm tra vai trò của họ. Quyền vẫn nên được cấp phát thông qua vai trò. ([C7](https://owasp.org/www-project-proactive-controls/#div-numbering))  
  L1: — · L2: ✓ · L3: ✓ · CWE: 275

- [ ] **1.5.1** Xác minh rằng các yêu cầu về đầu vào và đầu ra định nghĩa rõ cách xử lý dữ liệu dựa trên loại, nội dung và các luật, quy định áp dụng cũng như tuân thủ chính sách khác.  
  L1: — · L2: ✓ · L3: ✓ · CWE: 1029

- [ ] **1.5.2** Xác minh rằng tuần tự hóa không được sử dụng khi giao tiếp với các client không đáng tin cậy. Nếu không thể, hãy bảo đảm áp dụng các biện pháp kiểm soát tính toàn vẹn phù hợp (và có thể cả mã hóa nếu gửi dữ liệu nhạy cảm) để ngăn các cuộc tấn công giải tuần tự hóa, bao gồm chèn đối tượng (object injection).  
  L1: — · L2: ✓ · L3: ✓ · CWE: 502

- [ ] **1.5.3** Xác minh rằng việc kiểm tra tính hợp lệ của đầu vào được thực thi trên tầng dịch vụ đáng tin cậy. ([C5](https://owasp.org/www-project-proactive-controls/#div-numbering))  
  L1: — · L2: ✓ · L3: ✓ · CWE: 602

- [ ] **1.5.4** Xác minh rằng việc mã hóa đầu ra diễn ra gần hoặc bởi trình thông dịch mà đầu ra đó dành cho. ([C4](https://owasp.org/www-project-proactive-controls/#div-numbering))  
  L1: — · L2: ✓ · L3: ✓ · CWE: 116

- [ ] **1.6.1** Xác minh rằng có chính sách rõ ràng về quản lý khóa mật mã và vòng đời khóa mật mã tuân theo một tiêu chuẩn quản lý khóa như NIST SP 800-57.  
  L1: — · L2: ✓ · L3: ✓ · CWE: 320

- [ ] **1.6.2** Xác minh rằng các bên sử dụng dịch vụ mật mã bảo vệ vật liệu khóa và các bí mật khác bằng cách dùng kho khóa (key vault) hoặc các giải pháp thay thế dựa trên API.  
  L1: — · L2: ✓ · L3: ✓ · CWE: 320

- [ ] **1.6.3** Xác minh rằng mọi khóa và mật khẩu đều có thể thay thế được và là một phần của quy trình được định nghĩa rõ để mã hóa lại dữ liệu nhạy cảm.  
  L1: — · L2: ✓ · L3: ✓ · CWE: 320

- [ ] **1.6.4** Xác minh rằng kiến trúc coi các bí mật phía client--chẳng hạn khóa đối xứng, mật khẩu hoặc token API--là không an toàn và không bao giờ dùng chúng để bảo vệ hoặc truy cập dữ liệu nhạy cảm.  
  L1: — · L2: ✓ · L3: ✓ · CWE: 320

- [ ] **1.7.1** Xác minh rằng một định dạng và cách tiếp cận ghi nhật ký chung được sử dụng trên toàn hệ thống. ([C9](https://owasp.org/www-project-proactive-controls/#div-numbering))  
  L1: — · L2: ✓ · L3: ✓ · CWE: 1009

- [ ] **1.7.2** Xác minh rằng nhật ký được truyền một cách an toàn đến một hệ thống, tốt nhất là hệ thống từ xa, để phân tích, phát hiện, cảnh báo và báo cáo leo thang. ([C9](https://owasp.org/www-project-proactive-controls/#div-numbering))  
  L1: — · L2: ✓ · L3: ✓ · CWE: —

- [ ] **1.8.1** Xác minh rằng mọi dữ liệu nhạy cảm đều được xác định và phân loại theo các mức bảo vệ.  
  L1: — · L2: ✓ · L3: ✓ · CWE: —

- [ ] **1.8.2** Xác minh rằng mọi mức bảo vệ đều có một bộ yêu cầu bảo vệ đi kèm, chẳng hạn yêu cầu mã hóa, yêu cầu toàn vẹn, lưu giữ, quyền riêng tư và các yêu cầu bảo mật khác, và các yêu cầu này được áp dụng trong kiến trúc.  
  L1: — · L2: ✓ · L3: ✓ · CWE: —

- [ ] **1.9.1** Xác minh ứng dụng mã hóa việc truyền thông giữa các thành phần, đặc biệt khi các thành phần này nằm trong các container, hệ thống, địa điểm hoặc nhà cung cấp đám mây khác nhau. ([C3](https://owasp.org/www-project-proactive-controls/#div-numbering))  
  L1: — · L2: ✓ · L3: ✓ · CWE: 319

- [ ] **1.9.2** Xác minh rằng các thành phần ứng dụng kiểm tra tính xác thực của mỗi phía trong một liên kết truyền thông để ngăn các cuộc tấn công kẻ đứng giữa (person-in-the-middle). Ví dụ, các thành phần ứng dụng nên kiểm tra chứng chỉ TLS và chuỗi chứng chỉ.  
  L1: — · L2: ✓ · L3: ✓ · CWE: 295

- [ ] **1.10.1** Xác minh rằng hệ thống kiểm soát mã nguồn đang được sử dụng, với các quy trình bảo đảm mỗi lần check-in đều đi kèm các issue hoặc phiếu thay đổi. Hệ thống kiểm soát mã nguồn nên có kiểm soát truy cập và người dùng có thể định danh để cho phép truy vết mọi thay đổi.  
  L1: — · L2: ✓ · L3: ✓ · CWE: 284

- [ ] **1.11.1** Xác minh việc định nghĩa và lập tài liệu mọi thành phần ứng dụng theo các chức năng nghiệp vụ hoặc bảo mật mà chúng cung cấp.  
  L1: — · L2: ✓ · L3: ✓ · CWE: 1059

- [ ] **1.11.2** Xác minh rằng mọi luồng logic nghiệp vụ có giá trị cao, bao gồm xác thực, quản lý phiên và kiểm soát truy cập, không dùng chung trạng thái chưa được đồng bộ hóa.  
  L1: — · L2: ✓ · L3: ✓ · CWE: 362

- [ ] **1.11.3** Xác minh rằng mọi luồng logic nghiệp vụ có giá trị cao, bao gồm xác thực, quản lý phiên và kiểm soát truy cập, đều an toàn luồng (thread safe) và chống được các điều kiện tranh chấp thời điểm kiểm tra - thời điểm sử dụng (time-of-check và time-of-use).  
  L1: — · L2: — · L3: ✓ · CWE: 367

- [ ] **1.12.2** Xác minh rằng các tệp do người dùng tải lên - nếu cần hiển thị hoặc tải xuống từ ứng dụng - được phân phối bằng tải xuống dạng octet stream, hoặc từ một tên miền không liên quan, chẳng hạn một bucket lưu trữ tệp trên đám mây. Triển khai Chính sách bảo mật nội dung (CSP) phù hợp để giảm rủi ro từ các vector XSS hoặc các cuộc tấn công khác từ tệp được tải lên.  
  L1: — · L2: ✓ · L3: ✓ · CWE: 646

- [ ] **1.14.1** Xác minh việc phân tách các thành phần có mức tin cậy khác nhau thông qua các biện pháp kiểm soát bảo mật được định nghĩa rõ, quy tắc tường lửa, API gateway, reverse proxy, nhóm bảo mật trên đám mây hoặc các cơ chế tương tự.  
  L1: — · L2: ✓ · L3: ✓ · CWE: 923

- [ ] **1.14.2** Xác minh rằng chữ ký nhị phân, kết nối tin cậy và các điểm cuối đã được xác minh được sử dụng để triển khai các tệp nhị phân đến các thiết bị từ xa.  
  L1: — · L2: ✓ · L3: ✓ · CWE: 494

- [ ] **1.14.3** Xác minh rằng pipeline build cảnh báo về các thành phần lỗi thời hoặc không an toàn và thực hiện các hành động phù hợp.  
  L1: — · L2: ✓ · L3: ✓ · CWE: 1104

- [ ] **1.14.4** Xác minh rằng pipeline build chứa một bước build để tự động xây dựng và xác minh việc triển khai an toàn của ứng dụng, đặc biệt nếu hạ tầng ứng dụng được định nghĩa bằng phần mềm, chẳng hạn các script build môi trường đám mây.  
  L1: — · L2: ✓ · L3: ✓ · CWE: —

- [ ] **1.14.5** Xác minh rằng các bản triển khai ứng dụng thực hiện đầy đủ việc sandbox, container hóa và/hoặc cô lập ở mức mạng để làm chậm và ngăn cản kẻ tấn công tấn công các ứng dụng khác, đặc biệt khi chúng thực hiện các hành động nhạy cảm hoặc nguy hiểm như giải tuần tự hóa. ([C5](https://owasp.org/www-project-proactive-controls/#div-numbering))  
  L1: — · L2: ✓ · L3: ✓ · CWE: 265

- [ ] **1.14.6** Xác minh ứng dụng không sử dụng các công nghệ phía client không được hỗ trợ, không an toàn hoặc đã lỗi thời như plugin NSAPI, Flash, Shockwave, ActiveX, Silverlight, NACL hoặc Java applet phía client.  
  L1: — · L2: ✓ · L3: ✓ · CWE: 477

## V2 Xác thực

- [ ] **2.1.1** Xác minh rằng mật khẩu do người dùng đặt có độ dài tối thiểu 12 ký tự (sau khi gộp nhiều khoảng trắng liên tiếp). ([C6](https://owasp.org/www-project-proactive-controls/#div-numbering))  
  L1: ✓ · L2: ✓ · L3: ✓ · CWE: 521 · NIST: 5.1.1.2

- [ ] **2.1.2** Xác minh rằng mật khẩu có độ dài tối thiểu 64 ký tự được cho phép, và mật khẩu dài hơn 128 ký tự bị từ chối. ([C6](https://owasp.org/www-project-proactive-controls/#div-numbering))  
  L1: ✓ · L2: ✓ · L3: ✓ · CWE: 521 · NIST: 5.1.1.2

- [ ] **2.1.3** Xác minh rằng không thực hiện cắt bớt mật khẩu. Tuy nhiên, nhiều khoảng trắng liên tiếp có thể được thay bằng một khoảng trắng duy nhất. ([C6](https://owasp.org/www-project-proactive-controls/#div-numbering))  
  L1: ✓ · L2: ✓ · L3: ✓ · CWE: 521 · NIST: 5.1.1.2

- [ ] **2.1.4** Xác minh rằng mọi ký tự Unicode có thể in được, bao gồm các ký tự trung lập về ngôn ngữ như khoảng trắng và Emoji, đều được phép dùng trong mật khẩu.  
  L1: ✓ · L2: ✓ · L3: ✓ · CWE: 521 · NIST: 5.1.1.2

- [ ] **2.1.5** Xác minh người dùng có thể đổi mật khẩu của mình.  
  L1: ✓ · L2: ✓ · L3: ✓ · CWE: 620 · NIST: 5.1.1.2

- [ ] **2.1.6** Xác minh rằng chức năng đổi mật khẩu yêu cầu mật khẩu hiện tại và mật khẩu mới của người dùng.  
  L1: ✓ · L2: ✓ · L3: ✓ · CWE: 620 · NIST: 5.1.1.2

- [ ] **2.1.7** Xác minh rằng mật khẩu được gửi trong quá trình đăng ký tài khoản, đăng nhập và đổi mật khẩu được kiểm tra đối chiếu với một tập các mật khẩu đã bị lộ, hoặc cục bộ (chẳng hạn 1.000 hoặc 10.000 mật khẩu phổ biến nhất phù hợp với chính sách mật khẩu của hệ thống) hoặc dùng một API bên ngoài. Nếu dùng API, nên dùng bằng chứng không tri thức (zero knowledge proof) hoặc cơ chế khác để bảo đảm mật khẩu dạng văn bản thuần không được gửi đi hoặc không được dùng khi xác minh tình trạng bị lộ của mật khẩu. Nếu mật khẩu đã bị lộ, ứng dụng phải yêu cầu người dùng đặt mật khẩu mới chưa bị lộ. ([C6](https://owasp.org/www-project-proactive-controls/#div-numbering))  
  L1: ✓ · L2: ✓ · L3: ✓ · CWE: 521 · NIST: 5.1.1.2

- [ ] **2.1.8** Xác minh rằng có cung cấp thanh đo độ mạnh mật khẩu để giúp người dùng đặt mật khẩu mạnh hơn.  
  L1: ✓ · L2: ✓ · L3: ✓ · CWE: 521 · NIST: 5.1.1.2

- [ ] **2.1.9** Xác minh rằng không có quy tắc cấu thành mật khẩu hạn chế loại ký tự được phép. Không được yêu cầu chữ hoa hoặc chữ thường hoặc chữ số hoặc ký tự đặc biệt. ([C6](https://owasp.org/www-project-proactive-controls/#div-numbering))  
  L1: ✓ · L2: ✓ · L3: ✓ · CWE: 521 · NIST: 5.1.1.2

- [ ] **2.1.10** Xác minh rằng không có yêu cầu xoay vòng thông tin xác thực định kỳ hoặc lịch sử mật khẩu.  
  L1: ✓ · L2: ✓ · L3: ✓ · CWE: 263 · NIST: 5.1.1.2

- [ ] **2.1.11** Xác minh rằng chức năng "dán" (paste), trình hỗ trợ mật khẩu của trình duyệt và các trình quản lý mật khẩu bên ngoài được cho phép.  
  L1: ✓ · L2: ✓ · L3: ✓ · CWE: 521 · NIST: 5.1.1.2

- [ ] **2.1.12** Xác minh rằng người dùng có thể chọn tạm thời xem toàn bộ mật khẩu đang bị che, hoặc tạm thời xem ký tự cuối cùng vừa nhập của mật khẩu trên các nền tảng không có sẵn chức năng này.  
  L1: ✓ · L2: ✓ · L3: ✓ · CWE: 521 · NIST: 5.1.1.2

- [ ] **2.2.1** Xác minh rằng các biện pháp kiểm soát chống tự động hóa có hiệu quả trong việc giảm thiểu kiểm thử thông tin xác thực bị lộ, tấn công vét cạn (brute force) và tấn công khóa tài khoản. Các biện pháp này bao gồm chặn các mật khẩu bị lộ phổ biến nhất, khóa mềm, giới hạn tốc độ, CAPTCHA, độ trễ tăng dần giữa các lần thử, hạn chế địa chỉ IP, hoặc các hạn chế dựa trên rủi ro như vị trí, lần đăng nhập đầu tiên trên một thiết bị, các lần thử mở khóa tài khoản gần đây, hoặc tương tự. Xác minh rằng không thể có quá 100 lần thử thất bại mỗi giờ trên một tài khoản.  
  L1: ✓ · L2: ✓ · L3: ✓ · CWE: 307 · NIST: 5.2.2 / 5.1.1.2 / 5.1.4.2 / 5.1.5.2

- [ ] **2.2.2** Xác minh rằng việc dùng các bộ xác thực yếu (như SMS và email) bị giới hạn ở xác minh thứ cấp và phê duyệt giao dịch, và không thay thế cho các phương thức xác thực an toàn hơn. Xác minh rằng các phương thức mạnh hơn được đưa ra trước các phương thức yếu, người dùng nhận thức được các rủi ro, hoặc có các biện pháp phù hợp để hạn chế rủi ro bị xâm phạm tài khoản.  
  L1: ✓ · L2: ✓ · L3: ✓ · CWE: 304 · NIST: 5.2.10

- [ ] **2.2.3** Xác minh rằng các thông báo an toàn được gửi đến người dùng sau khi cập nhật thông tin xác thực, chẳng hạn đặt lại thông tin xác thực, thay đổi email hoặc địa chỉ, đăng nhập từ các vị trí lạ hoặc rủi ro. Nên dùng thông báo đẩy (push) - thay vì SMS hoặc email - nhưng nếu không có thông báo đẩy, SMS hoặc email vẫn chấp nhận được miễn là không tiết lộ thông tin nhạy cảm trong thông báo.  
  L1: ✓ · L2: ✓ · L3: ✓ · CWE: 620 · NIST: —

- [ ] **2.2.4** Xác minh khả năng chống mạo danh trước tấn công lừa đảo (phishing), chẳng hạn dùng xác thực đa yếu tố, thiết bị mật mã có chủ đích (như khóa kết nối có thao tác nhấn để xác thực), hoặc ở các mức AAL cao hơn, chứng chỉ phía client.  
  L1: — · L2: — · L3: ✓ · CWE: 308 · NIST: 5.2.5

- [ ] **2.2.5** Xác minh rằng khi Nhà cung cấp dịch vụ thông tin xác thực (CSP) và ứng dụng xác minh xác thực được tách riêng, TLS xác thực lẫn nhau (mutually authenticated TLS) được thiết lập giữa hai điểm cuối.  
  L1: — · L2: — · L3: ✓ · CWE: 319 · NIST: 5.2.6

- [ ] **2.2.6** Xác minh khả năng chống phát lại (replay) thông qua việc bắt buộc sử dụng thiết bị Mật khẩu dùng một lần (OTP), bộ xác thực mật mã hoặc mã tra cứu.  
  L1: — · L2: — · L3: ✓ · CWE: 308 · NIST: 5.2.8

- [ ] **2.2.7** Xác minh ý định xác thực bằng cách yêu cầu nhập token OTP hoặc một hành động do người dùng khởi tạo, chẳng hạn nhấn nút trên khóa phần cứng FIDO.  
  L1: — · L2: — · L3: ✓ · CWE: 308 · NIST: 5.2.9

- [ ] **2.3.1** Xác minh rằng mật khẩu ban đầu hoặc mã kích hoạt do hệ thống tạo ra NÊN được sinh ngẫu nhiên một cách an toàn, NÊN dài ít nhất 6 ký tự, CÓ THỂ chứa chữ cái và chữ số, và hết hạn sau một khoảng thời gian ngắn. Các bí mật ban đầu này không được phép trở thành mật khẩu dài hạn.  
  L1: ✓ · L2: ✓ · L3: ✓ · CWE: 330 · NIST: 5.1.1.2 / A.3

- [ ] **2.3.2** Xác minh rằng việc đăng ký và sử dụng các thiết bị xác thực do người dùng cung cấp được hỗ trợ, chẳng hạn token U2F hoặc FIDO.  
  L1: — · L2: ✓ · L3: ✓ · CWE: 308 · NIST: 6.1.3

- [ ] **2.3.3** Xác minh rằng hướng dẫn gia hạn được gửi với đủ thời gian để gia hạn các bộ xác thực có giới hạn thời gian.  
  L1: — · L2: ✓ · L3: ✓ · CWE: 287 · NIST: 6.1.4

- [ ] **2.4.1** Xác minh rằng mật khẩu được lưu trữ ở dạng chống được các cuộc tấn công ngoại tuyến. Mật khẩu PHẢI được thêm salt và băm bằng hàm dẫn xuất khóa một chiều hoặc hàm băm mật khẩu được phê duyệt. Các hàm dẫn xuất khóa và băm mật khẩu nhận đầu vào là mật khẩu, salt và hệ số chi phí khi tạo giá trị băm mật khẩu. ([C6](https://owasp.org/www-project-proactive-controls/#div-numbering))  
  L1: — · L2: ✓ · L3: ✓ · CWE: 916 · NIST: 5.1.1.2

- [ ] **2.4.2** Xác minh rằng salt có độ dài ít nhất 32 bit và được chọn tùy ý để giảm thiểu va chạm giá trị salt giữa các giá trị băm được lưu trữ. Với mỗi thông tin xác thực, một giá trị salt duy nhất và giá trị băm kết quả PHẢI được lưu trữ. ([C6](https://owasp.org/www-project-proactive-controls/#div-numbering))  
  L1: — · L2: ✓ · L3: ✓ · CWE: 916 · NIST: 5.1.1.2

- [ ] **2.4.3** Xác minh rằng nếu dùng PBKDF2, số vòng lặp NÊN lớn nhất mà hiệu năng máy chủ xác minh cho phép, thường là ít nhất 100.000 vòng lặp. ([C6](https://owasp.org/www-project-proactive-controls/#div-numbering))  
  L1: — · L2: ✓ · L3: ✓ · CWE: 916 · NIST: 5.1.1.2

- [ ] **2.4.4** Xác minh rằng nếu dùng bcrypt, hệ số công việc (work factor) NÊN lớn nhất mà hiệu năng máy chủ xác minh cho phép, với mức tối thiểu là 10. ([C6](https://owasp.org/www-project-proactive-controls/#div-numbering))  
  L1: — · L2: ✓ · L3: ✓ · CWE: 916 · NIST: 5.1.1.2

- [ ] **2.4.5** Xác minh rằng một vòng lặp bổ sung của hàm dẫn xuất khóa được thực hiện, dùng giá trị salt là bí mật và chỉ bên xác minh biết. Tạo giá trị salt bằng bộ sinh bit ngẫu nhiên được phê duyệt [SP 800-90Ar1] và cung cấp ít nhất độ mạnh bảo mật tối thiểu được nêu trong bản sửa đổi mới nhất của SP 800-131A. Giá trị salt bí mật PHẢI được lưu trữ tách biệt với các mật khẩu đã băm (ví dụ, trong một thiết bị chuyên dụng như mô-đun bảo mật phần cứng).  
  L1: — · L2: ✓ · L3: ✓ · CWE: 916 · NIST: 5.1.1.2

- [ ] **2.5.1** Xác minh rằng bí mật kích hoạt ban đầu hoặc khôi phục do hệ thống tạo ra không được gửi cho người dùng ở dạng văn bản thuần. ([C6](https://owasp.org/www-project-proactive-controls/#div-numbering))  
  L1: ✓ · L2: ✓ · L3: ✓ · CWE: 640 · NIST: 5.1.1.2

- [ ] **2.5.2** Xác minh rằng không có gợi ý mật khẩu hoặc xác thực dựa trên tri thức (cái gọi là "câu hỏi bí mật").  
  L1: ✓ · L2: ✓ · L3: ✓ · CWE: 640 · NIST: 5.1.1.2

- [ ] **2.5.3** Xác minh rằng việc khôi phục thông tin xác thực mật khẩu không tiết lộ mật khẩu hiện tại theo bất kỳ cách nào. ([C6](https://owasp.org/www-project-proactive-controls/#div-numbering))  
  L1: ✓ · L2: ✓ · L3: ✓ · CWE: 640 · NIST: 5.1.1.2

- [ ] **2.5.4** Xác minh rằng không có tài khoản dùng chung hoặc mặc định (ví dụ "root", "admin" hoặc "sa").  
  L1: ✓ · L2: ✓ · L3: ✓ · CWE: 16 · NIST: 5.1.1.2 / A.3

- [ ] **2.5.5** Xác minh rằng nếu một yếu tố xác thực bị thay đổi hoặc thay thế, người dùng được thông báo về sự kiện này.  
  L1: ✓ · L2: ✓ · L3: ✓ · CWE: 304 · NIST: 6.1.2.3

- [ ] **2.5.6** Xác minh rằng quên mật khẩu và các đường dẫn khôi phục khác dùng cơ chế khôi phục an toàn, chẳng hạn OTP dựa trên thời gian (TOTP) hoặc token mềm khác, thông báo đẩy trên thiết bị di động, hoặc một cơ chế khôi phục ngoại tuyến khác. ([C6](https://owasp.org/www-project-proactive-controls/#div-numbering))  
  L1: ✓ · L2: ✓ · L3: ✓ · CWE: 640 · NIST: 5.1.1.2

- [ ] **2.5.7** Xác minh rằng nếu mất các yếu tố xác thực OTP hoặc đa yếu tố, việc chứng minh danh tính được thực hiện ở cùng mức như khi đăng ký ban đầu.  
  L1: — · L2: ✓ · L3: ✓ · CWE: 308 · NIST: 6.1.2.3

- [ ] **2.6.1** Xác minh rằng bí mật tra cứu chỉ có thể dùng một lần.  
  L1: — · L2: ✓ · L3: ✓ · CWE: 308 · NIST: 5.1.2.2

- [ ] **2.6.2** Xác minh rằng bí mật tra cứu có đủ tính ngẫu nhiên (112 bit entropy), hoặc nếu dưới 112 bit entropy, được thêm salt ngẫu nhiên duy nhất 32 bit và băm bằng hàm băm một chiều được phê duyệt.  
  L1: — · L2: ✓ · L3: ✓ · CWE: 330 · NIST: 5.1.2.2

- [ ] **2.6.3** Xác minh rằng bí mật tra cứu chống được các cuộc tấn công ngoại tuyến, chẳng hạn các giá trị có thể đoán trước.  
  L1: — · L2: ✓ · L3: ✓ · CWE: 310 · NIST: 5.1.2.2

- [ ] **2.7.1** Xác minh rằng các bộ xác thực ngoài băng tần dạng văn bản thuần (NIST "bị hạn chế"), chẳng hạn SMS hoặc PSTN, không được cung cấp theo mặc định, và các lựa chọn thay thế mạnh hơn như thông báo đẩy được đưa ra trước.  
  L1: ✓ · L2: ✓ · L3: ✓ · CWE: 287 · NIST: 5.1.3.2

- [ ] **2.7.2** Xác minh rằng bộ xác minh ngoài băng tần làm hết hạn các yêu cầu, mã hoặc token xác thực ngoài băng tần sau 10 phút.  
  L1: ✓ · L2: ✓ · L3: ✓ · CWE: 287 · NIST: 5.1.3.2

- [ ] **2.7.3** Xác minh rằng các yêu cầu, mã hoặc token xác thực của bộ xác minh ngoài băng tần chỉ dùng được một lần, và chỉ cho yêu cầu xác thực ban đầu.  
  L1: ✓ · L2: ✓ · L3: ✓ · CWE: 287 · NIST: 5.1.3.2

- [ ] **2.7.4** Xác minh rằng bộ xác thực ngoài băng tần và bộ xác minh giao tiếp qua một kênh độc lập an toàn.  
  L1: ✓ · L2: ✓ · L3: ✓ · CWE: 523 · NIST: 5.1.3.2

- [ ] **2.7.5** Xác minh rằng bộ xác minh ngoài băng tần chỉ lưu giữ phiên bản đã băm của mã xác thực.  
  L1: — · L2: ✓ · L3: ✓ · CWE: 256 · NIST: 5.1.3.2

- [ ] **2.7.6** Xác minh rằng mã xác thực ban đầu được tạo bởi bộ sinh số ngẫu nhiên an toàn, chứa ít nhất 20 bit entropy (thường số ngẫu nhiên sáu chữ số là đủ).  
  L1: — · L2: ✓ · L3: ✓ · CWE: 310 · NIST: 5.1.3.2

- [ ] **2.8.1** Xác minh rằng OTP dựa trên thời gian có thời gian tồn tại được xác định trước khi hết hạn.  
  L1: ✓ · L2: ✓ · L3: ✓ · CWE: 613 · NIST: 5.1.4.2 / 5.1.5.2

- [ ] **2.8.2** Xác minh rằng các khóa đối xứng dùng để xác minh OTP được gửi lên được bảo vệ nghiêm ngặt, chẳng hạn dùng mô-đun bảo mật phần cứng hoặc kho lưu trữ khóa dựa trên hệ điều hành an toàn.  
  L1: — · L2: ✓ · L3: ✓ · CWE: 320 · NIST: 5.1.4.2 / 5.1.5.2

- [ ] **2.8.3** Xác minh rằng các thuật toán mật mã được phê duyệt được sử dụng trong việc tạo, khởi tạo (seeding) và xác minh OTP.  
  L1: — · L2: ✓ · L3: ✓ · CWE: 326 · NIST: 5.1.4.2 / 5.1.5.2

- [ ] **2.8.4** Xác minh rằng OTP dựa trên thời gian chỉ có thể dùng một lần trong khoảng thời gian hiệu lực.  
  L1: — · L2: ✓ · L3: ✓ · CWE: 287 · NIST: 5.1.4.2 / 5.1.5.2

- [ ] **2.8.5** Xác minh rằng nếu một token OTP đa yếu tố dựa trên thời gian bị dùng lại trong khoảng thời gian hiệu lực, việc đó được ghi nhật ký và bị từ chối, đồng thời gửi thông báo an toàn đến người giữ thiết bị.  
  L1: — · L2: ✓ · L3: ✓ · CWE: 287 · NIST: 5.1.5.2

- [ ] **2.8.6** Xác minh rằng bộ tạo OTP đơn yếu tố vật lý có thể bị thu hồi trong trường hợp bị đánh cắp hoặc mất. Bảo đảm việc thu hồi có hiệu lực ngay lập tức trên các phiên đang đăng nhập, bất kể vị trí.  
  L1: — · L2: ✓ · L3: ✓ · CWE: 613 · NIST: 5.2.1

- [ ] **2.8.7** Xác minh rằng bộ xác thực sinh trắc học chỉ được dùng làm yếu tố thứ cấp kết hợp với một thứ bạn có hoặc một thứ bạn biết.  
  L1: — · L2: o · L3: ✓ · CWE: 308 · NIST: 5.2.3

- [ ] **2.9.1** Xác minh rằng các khóa mật mã dùng trong xác minh được lưu trữ an toàn và được bảo vệ khỏi bị tiết lộ, chẳng hạn dùng Trusted Platform Module (TPM) hoặc Hardware Security Module (HSM), hoặc một dịch vụ HĐH có thể dùng kho lưu trữ an toàn này.  
  L1: — · L2: ✓ · L3: ✓ · CWE: 320 · NIST: 5.1.7.2

- [ ] **2.9.2** Xác minh rằng nonce thử thách có độ dài ít nhất 64 bit, và là duy nhất về mặt thống kê hoặc duy nhất trong suốt vòng đời của thiết bị mật mã.  
  L1: — · L2: ✓ · L3: ✓ · CWE: 330 · NIST: 5.1.7.2

- [ ] **2.9.3** Xác minh rằng các thuật toán mật mã được phê duyệt được sử dụng trong việc tạo, khởi tạo và xác minh.  
  L1: — · L2: ✓ · L3: ✓ · CWE: 327 · NIST: 5.1.7.2

- [ ] **2.10.1** Xác minh rằng các bí mật nội bộ giữa các dịch vụ không dựa vào thông tin xác thực không thay đổi như mật khẩu, khóa API hoặc tài khoản dùng chung có đặc quyền.  
  L1: — · L2: OS assisted · L3: HSM · CWE: 287 · NIST: 5.1.1.1

- [ ] **2.10.2** Xác minh rằng nếu cần mật khẩu cho xác thực dịch vụ, tài khoản dịch vụ được dùng không phải là thông tin xác thực mặc định. (ví dụ root/root hoặc admin/admin là mặc định ở một số dịch vụ khi cài đặt).  
  L1: — · L2: OS assisted · L3: HSM · CWE: 255 · NIST: 5.1.1.1

- [ ] **2.10.3** Xác minh rằng mật khẩu được lưu trữ với mức bảo vệ đủ để ngăn các cuộc tấn công khôi phục ngoại tuyến, bao gồm truy cập hệ thống cục bộ.  
  L1: — · L2: OS assisted · L3: HSM · CWE: 522 · NIST: 5.1.1.1

- [ ] **2.10.4** Xác minh rằng mật khẩu, tích hợp với cơ sở dữ liệu và hệ thống bên thứ ba, seed và bí mật nội bộ, và khóa API được quản lý an toàn và không nằm trong mã nguồn hoặc được lưu trong các kho mã nguồn. Việc lưu trữ như vậy NÊN chống được tấn công ngoại tuyến. Khuyến nghị dùng kho khóa phần mềm an toàn (L1), TPM phần cứng, hoặc HSM (L3) để lưu trữ mật khẩu.  
  L1: — · L2: OS assisted · L3: HSM · CWE: 798 · NIST: —

## V3 Quản lý phiên

- [ ] **3.1.1** Xác minh rằng ứng dụng không bao giờ để lộ token phiên trong các tham số URL.  
  L1: ✓ · L2: ✓ · L3: ✓ · CWE: 598 · NIST: —

- [ ] **3.2.1** Xác minh rằng ứng dụng tạo token phiên mới khi người dùng xác thực. ([C6](https://owasp.org/www-project-proactive-controls/#div-numbering))  
  L1: ✓ · L2: ✓ · L3: ✓ · CWE: 384 · NIST: 7.1

- [ ] **3.2.2** Xác minh rằng token phiên có ít nhất 64 bit entropy. ([C6](https://owasp.org/www-project-proactive-controls/#div-numbering))  
  L1: ✓ · L2: ✓ · L3: ✓ · CWE: 331 · NIST: 7.1

- [ ] **3.2.3** Xác minh rằng ứng dụng chỉ lưu token phiên trong trình duyệt bằng các phương pháp an toàn như cookie được bảo vệ phù hợp (xem mục 3.4) hoặc HTML 5 session storage.  
  L1: ✓ · L2: ✓ · L3: ✓ · CWE: 539 · NIST: 7.1

- [ ] **3.2.4** Xác minh rằng token phiên được tạo bằng các thuật toán mật mã được phê duyệt. ([C6](https://owasp.org/www-project-proactive-controls/#div-numbering))  
  L1: — · L2: ✓ · L3: ✓ · CWE: 331 · NIST: 7.1

- [ ] **3.3.1** Xác minh rằng đăng xuất và hết hạn làm vô hiệu hóa token phiên, sao cho nút quay lại hoặc một bên phụ thuộc (relying party) phía sau không tiếp tục phiên đã xác thực, bao gồm giữa các bên phụ thuộc. ([C6](https://owasp.org/www-project-proactive-controls/#div-numbering))  
  L1: ✓ · L2: ✓ · L3: ✓ · CWE: 613 · NIST: 7.1

- [ ] **3.3.2** Nếu các bộ xác thực cho phép người dùng duy trì trạng thái đăng nhập, xác minh rằng việc xác thực lại diễn ra định kỳ cả khi đang sử dụng tích cực hoặc sau một khoảng thời gian không hoạt động. ([C6](https://owasp.org/www-project-proactive-controls/#div-numbering))  
  L1: 30 ngày · L2: 12 giờ hoặc 30 phút không hoạt động, 2FA tùy chọn · L3: 12 giờ hoặc 15 phút không hoạt động, kèm 2FA · CWE: 613 · NIST: 7.2

- [ ] **3.3.3** Xác minh rằng ứng dụng cung cấp tùy chọn chấm dứt tất cả các phiên đang hoạt động khác sau khi đổi mật khẩu thành công (bao gồm đổi qua đặt lại/khôi phục mật khẩu), và điều này có hiệu lực trên toàn ứng dụng, đăng nhập liên kết (nếu có) và mọi bên phụ thuộc.  
  L1: — · L2: ✓ · L3: ✓ · CWE: 613 · NIST: —

- [ ] **3.3.4** Xác minh rằng người dùng có thể xem và (sau khi nhập lại thông tin đăng nhập) đăng xuất khỏi bất kỳ hoặc tất cả các phiên và thiết bị đang hoạt động.  
  L1: — · L2: ✓ · L3: ✓ · CWE: 613 · NIST: 7.1

- [ ] **3.4.1** Xác minh rằng token phiên dựa trên cookie có thuộc tính 'Secure' được đặt. ([C6](https://owasp.org/www-project-proactive-controls/#div-numbering))  
  L1: ✓ · L2: ✓ · L3: ✓ · CWE: 614 · NIST: 7.1.1

- [ ] **3.4.2** Xác minh rằng token phiên dựa trên cookie có thuộc tính 'HttpOnly' được đặt. ([C6](https://owasp.org/www-project-proactive-controls/#div-numbering))  
  L1: ✓ · L2: ✓ · L3: ✓ · CWE: 1004 · NIST: 7.1.1

- [ ] **3.4.3** Xác minh rằng token phiên dựa trên cookie sử dụng thuộc tính 'SameSite' để hạn chế mức độ phơi nhiễm trước các cuộc tấn công giả mạo yêu cầu chéo trang (cross-site request forgery). ([C6](https://owasp.org/www-project-proactive-controls/#div-numbering))  
  L1: ✓ · L2: ✓ · L3: ✓ · CWE: 16 · NIST: 7.1.1

- [ ] **3.4.4** Xác minh rằng token phiên dựa trên cookie dùng tiền tố "__Host-" để cookie chỉ được gửi đến máy chủ đã đặt cookie ban đầu.  
  L1: ✓ · L2: ✓ · L3: ✓ · CWE: 16 · NIST: 7.1.1

- [ ] **3.4.5** Xác minh rằng nếu ứng dụng được công bố dưới một tên miền cùng với các ứng dụng khác có đặt hoặc dùng cookie phiên có thể làm lộ cookie phiên, hãy đặt thuộc tính path trong token phiên dựa trên cookie bằng đường dẫn chính xác nhất có thể. ([C6](https://owasp.org/www-project-proactive-controls/#div-numbering))  
  L1: ✓ · L2: ✓ · L3: ✓ · CWE: 16 · NIST: 7.1.1

- [ ] **3.5.1** Xác minh rằng ứng dụng cho phép người dùng thu hồi các token OAuth hình thành quan hệ tin cậy với các ứng dụng được liên kết.  
  L1: — · L2: ✓ · L3: ✓ · CWE: 290 · NIST: 7.1.2

- [ ] **3.5.2** Xác minh rằng ứng dụng dùng token phiên thay vì các bí mật và khóa API tĩnh, ngoại trừ các triển khai cũ (legacy).  
  L1: — · L2: ✓ · L3: ✓ · CWE: 798 · NIST: —

- [ ] **3.5.3** Xác minh rằng token phiên phi trạng thái (stateless) sử dụng chữ ký số, mã hóa và các biện pháp đối phó khác để bảo vệ chống lại các cuộc tấn công giả mạo/can thiệp (tampering), bao bọc (enveloping), phát lại (replay), mật mã rỗng (null cipher) và thay thế khóa (key substitution).  
  L1: — · L2: ✓ · L3: ✓ · CWE: 345 · NIST: —

- [ ] **3.6.1** Xác minh rằng các Relying Party (RP) chỉ định thời gian xác thực tối đa cho các Credential Service Provider (CSP) và các CSP xác thực lại người dùng nếu họ không dùng phiên trong khoảng thời gian đó.  
  L1: — · L2: — · L3: ✓ · CWE: 613 · NIST: 7.2.1

- [ ] **3.6.2** Xác minh rằng các Credential Service Provider (CSP) thông báo cho các Relying Party (RP) về sự kiện xác thực gần nhất, để RP xác định có cần xác thực lại người dùng hay không.  
  L1: — · L2: — · L3: ✓ · CWE: 613 · NIST: 7.2.1

- [ ] **3.7.1** Xác minh rằng ứng dụng bảo đảm một phiên đăng nhập đầy đủ, hợp lệ hoặc yêu cầu xác thực lại hoặc xác minh thứ cấp trước khi cho phép bất kỳ giao dịch nhạy cảm hoặc thay đổi tài khoản nào.  
  L1: ✓ · L2: ✓ · L3: ✓ · CWE: 306 · NIST: —

## V4 Kiểm soát truy cập

- [ ] **4.1.1** Xác minh rằng ứng dụng thực thi các quy tắc kiểm soát truy cập trên một tầng dịch vụ đáng tin cậy, đặc biệt khi có kiểm soát truy cập phía máy khách mà có thể bị vượt qua.  
  L1: ✓ · L2: ✓ · L3: ✓ · CWE: 602

- [ ] **4.1.2** Xác minh rằng mọi thuộc tính của người dùng và dữ liệu cũng như thông tin chính sách được các kiểm soát truy cập sử dụng không thể bị người dùng cuối thao túng trừ khi được cho phép cụ thể.  
  L1: ✓ · L2: ✓ · L3: ✓ · CWE: 639

- [ ] **4.1.3** Xác minh rằng nguyên tắc đặc quyền tối thiểu được áp dụng - người dùng chỉ được truy cập các chức năng, tệp dữ liệu, URL, controller, dịch vụ và các tài nguyên khác mà họ có quyền cụ thể. Điều này bao hàm việc bảo vệ chống giả mạo và leo thang đặc quyền. ([C7](https://owasp.org/www-project-proactive-controls/#div-numbering))  
  L1: ✓ · L2: ✓ · L3: ✓ · CWE: 285

- [ ] **4.1.5** Xác minh rằng các kiểm soát truy cập thất bại một cách an toàn, kể cả khi xảy ra ngoại lệ. ([C10](https://owasp.org/www-project-proactive-controls/#div-numbering))  
  L1: ✓ · L2: ✓ · L3: ✓ · CWE: 285

- [ ] **4.2.1** Xác minh rằng dữ liệu và API nhạy cảm được bảo vệ chống lại các cuộc tấn công Tham chiếu đối tượng trực tiếp không an toàn (IDOR) nhắm vào việc tạo, đọc, cập nhật và xóa bản ghi, chẳng hạn như tạo hoặc cập nhật bản ghi của người khác, xem bản ghi của tất cả mọi người, hoặc xóa toàn bộ bản ghi.  
  L1: ✓ · L2: ✓ · L3: ✓ · CWE: 639

- [ ] **4.2.2** Xác minh rằng ứng dụng hoặc framework thực thi cơ chế chống CSRF mạnh để bảo vệ các chức năng đã xác thực, và cơ chế chống tự động hóa hoặc chống CSRF hiệu quả bảo vệ các chức năng chưa xác thực.  
  L1: ✓ · L2: ✓ · L3: ✓ · CWE: 352

- [ ] **4.3.1** Xác minh rằng các giao diện quản trị sử dụng xác thực đa yếu tố phù hợp để ngăn chặn việc sử dụng trái phép.  
  L1: ✓ · L2: ✓ · L3: ✓ · CWE: 419

- [ ] **4.3.2** Xác minh rằng tính năng duyệt thư mục bị vô hiệu hóa trừ khi chủ ý muốn bật. Ngoài ra, ứng dụng không được cho phép phát hiện hoặc làm lộ siêu dữ liệu của tệp hoặc thư mục, chẳng hạn Thumbs.db, .DS_Store, các thư mục .git hoặc .svn.  
  L1: ✓ · L2: ✓ · L3: ✓ · CWE: 548

- [ ] **4.3.3** Xác minh rằng ứng dụng có phân quyền bổ sung (chẳng hạn xác thực tăng cường hoặc xác thực thích ứng) cho các hệ thống có giá trị thấp hơn, và / hoặc phân tách nhiệm vụ cho các ứng dụng có giá trị cao để thực thi các kiểm soát chống gian lận phù hợp với rủi ro của ứng dụng và các vụ gian lận trước đây.  
  L1: — · L2: ✓ · L3: ✓ · CWE: 732

## V5 Xác thực đầu vào, Làm sạch và Mã hóa đầu ra

- [ ] **5.1.1** Xác minh rằng ứng dụng có biện pháp phòng thủ chống lại các cuộc tấn công HTTP parameter pollution, đặc biệt nếu framework của ứng dụng không phân biệt nguồn của các tham số yêu cầu (GET, POST, cookie, header hoặc biến môi trường).  
  L1: ✓ · L2: ✓ · L3: ✓ · CWE: 235

- [ ] **5.1.2** Xác minh rằng các framework bảo vệ chống lại các cuộc tấn công gán tham số hàng loạt (mass parameter assignment), hoặc ứng dụng có biện pháp đối phó để bảo vệ chống lại việc gán tham số không an toàn, chẳng hạn đánh dấu các trường là private hoặc tương tự. ([C5](https://owasp.org/www-project-proactive-controls/#div-numbering))  
  L1: ✓ · L2: ✓ · L3: ✓ · CWE: 915

- [ ] **5.1.3** Xác minh rằng mọi đầu vào (trường biểu mẫu HTML, yêu cầu REST, tham số URL, HTTP header, cookie, tệp batch, nguồn cấp RSS, v.v.) được xác thực bằng xác thực khẳng định (danh sách cho phép). ([C5](https://owasp.org/www-project-proactive-controls/#div-numbering))  
  L1: ✓ · L2: ✓ · L3: ✓ · CWE: 20

- [ ] **5.1.4** Xác minh rằng dữ liệu có cấu trúc được định kiểu chặt chẽ và được xác thực theo một lược đồ đã định nghĩa, bao gồm ký tự cho phép, độ dài và mẫu (ví dụ số thẻ tín dụng, địa chỉ e-mail, số điện thoại, hoặc xác thực rằng hai trường liên quan là hợp lý, chẳng hạn kiểm tra quận/huyện và mã bưu chính khớp nhau). ([C5](https://owasp.org/www-project-proactive-controls/#div-numbering))  
  L1: ✓ · L2: ✓ · L3: ✓ · CWE: 20

- [ ] **5.1.5** Xác minh rằng việc chuyển hướng (redirect) và chuyển tiếp (forward) URL chỉ cho phép các đích nằm trong danh sách cho phép, hoặc hiển thị cảnh báo khi chuyển hướng đến nội dung có thể không đáng tin cậy.  
  L1: ✓ · L2: ✓ · L3: ✓ · CWE: 601

- [ ] **5.2.1** Xác minh rằng mọi đầu vào HTML không đáng tin cậy từ các trình soạn thảo WYSIWYG hoặc tương tự đều được làm sạch đúng cách bằng thư viện làm sạch HTML hoặc tính năng của framework. ([C5](https://owasp.org/www-project-proactive-controls/#div-numbering))  
  L1: ✓ · L2: ✓ · L3: ✓ · CWE: 116

- [ ] **5.2.2** Xác minh rằng dữ liệu phi cấu trúc được làm sạch để thực thi các biện pháp an toàn như ký tự cho phép và độ dài.  
  L1: ✓ · L2: ✓ · L3: ✓ · CWE: 138

- [ ] **5.2.3** Xác minh rằng ứng dụng làm sạch đầu vào của người dùng trước khi chuyển cho các hệ thống thư để bảo vệ chống SMTP hoặc IMAP injection.  
  L1: ✓ · L2: ✓ · L3: ✓ · CWE: 147

- [ ] **5.2.4** Xác minh rằng ứng dụng tránh sử dụng eval() hoặc các tính năng thực thi mã động khác. Khi không có lựa chọn thay thế, mọi đầu vào của người dùng được đưa vào phải được làm sạch hoặc đặt trong sandbox trước khi được thực thi.  
  L1: ✓ · L2: ✓ · L3: ✓ · CWE: 95

- [ ] **5.2.5** Xác minh rằng ứng dụng bảo vệ chống các cuộc tấn công template injection bằng cách bảo đảm mọi đầu vào của người dùng được đưa vào đều được làm sạch hoặc đặt trong sandbox.  
  L1: ✓ · L2: ✓ · L3: ✓ · CWE: 94

- [ ] **5.2.6** Xác minh rằng ứng dụng bảo vệ chống các cuộc tấn công SSRF, bằng cách xác thực hoặc làm sạch dữ liệu không đáng tin cậy hoặc siêu dữ liệu tệp HTTP, chẳng hạn tên tệp và các trường nhập URL, và sử dụng danh sách cho phép các giao thức, tên miền, đường dẫn và cổng.  
  L1: ✓ · L2: ✓ · L3: ✓ · CWE: 918

- [ ] **5.2.7** Xác minh rằng ứng dụng làm sạch, vô hiệu hóa hoặc đặt trong sandbox nội dung có thể chứa script của Scalable Vector Graphics (SVG) do người dùng cung cấp, đặc biệt liên quan đến XSS phát sinh từ các script nội tuyến (inline) và foreignObject.  
  L1: ✓ · L2: ✓ · L3: ✓ · CWE: 159

- [ ] **5.2.8** Xác minh rằng ứng dụng làm sạch, vô hiệu hóa hoặc đặt trong sandbox nội dung ngôn ngữ template có thể chứa script hoặc biểu thức do người dùng cung cấp, chẳng hạn Markdown, CSS hoặc XSL stylesheet, BBCode, hoặc tương tự.  
  L1: ✓ · L2: ✓ · L3: ✓ · CWE: 94

- [ ] **5.3.1** Xác minh rằng mã hóa đầu ra phù hợp với trình thông dịch và ngữ cảnh yêu cầu. Ví dụ, sử dụng các bộ mã hóa dành riêng cho giá trị HTML, thuộc tính HTML, JavaScript, tham số URL, HTTP header, SMTP và các loại khác tùy theo ngữ cảnh, đặc biệt đối với đầu vào không đáng tin cậy (ví dụ tên chứa Unicode hoặc dấu nháy đơn, chẳng hạn ねこ hoặc O'Hara). ([C4](https://owasp.org/www-project-proactive-controls/#div-numbering))  
  L1: ✓ · L2: ✓ · L3: ✓ · CWE: 116

- [ ] **5.3.2** Xác minh rằng mã hóa đầu ra giữ nguyên bộ ký tự và locale do người dùng chọn, sao cho mọi điểm mã Unicode đều hợp lệ và được xử lý an toàn. ([C4](https://owasp.org/www-project-proactive-controls/#div-numbering))  
  L1: ✓ · L2: ✓ · L3: ✓ · CWE: 176

- [ ] **5.3.3** Xác minh rằng việc thoát đầu ra theo ngữ cảnh, tốt nhất là tự động - hoặc trong trường hợp xấu nhất là thủ công - bảo vệ chống XSS dạng reflected, stored và DOM-based. ([C4](https://owasp.org/www-project-proactive-controls/#div-numbering))  
  L1: ✓ · L2: ✓ · L3: ✓ · CWE: 79

- [ ] **5.3.4** Xác minh rằng việc chọn dữ liệu hoặc các truy vấn cơ sở dữ liệu (ví dụ SQL, HQL, ORM, NoSQL) sử dụng truy vấn tham số hóa, ORM, entity framework, hoặc được bảo vệ theo cách khác khỏi các cuộc tấn công database injection. ([C3](https://owasp.org/www-project-proactive-controls/#div-numbering))  
  L1: ✓ · L2: ✓ · L3: ✓ · CWE: 89

- [ ] **5.3.5** Xác minh rằng khi không có cơ chế tham số hóa hoặc an toàn hơn, mã hóa đầu ra theo ngữ cảnh cụ thể được sử dụng để bảo vệ chống các cuộc tấn công injection, chẳng hạn dùng SQL escaping để bảo vệ chống SQL injection. ([C3, C4](https://owasp.org/www-project-proactive-controls/#div-numbering))  
  L1: ✓ · L2: ✓ · L3: ✓ · CWE: 89

- [ ] **5.3.6** Xác minh rằng ứng dụng bảo vệ chống các cuộc tấn công JSON injection, JSON eval và đánh giá biểu thức JavaScript. ([C4](https://owasp.org/www-project-proactive-controls/#div-numbering))  
  L1: ✓ · L2: ✓ · L3: ✓ · CWE: 830

- [ ] **5.3.7** Xác minh rằng ứng dụng bảo vệ chống các lỗ hổng LDAP injection, hoặc đã triển khai các biện pháp kiểm soát bảo mật cụ thể để ngăn chặn LDAP injection. ([C4](https://owasp.org/www-project-proactive-controls/#div-numbering))  
  L1: ✓ · L2: ✓ · L3: ✓ · CWE: 90

- [ ] **5.3.8** Xác minh rằng ứng dụng bảo vệ chống OS command injection và các lệnh gọi hệ điều hành sử dụng truy vấn HĐH tham số hóa hoặc sử dụng mã hóa đầu ra dòng lệnh theo ngữ cảnh. ([C4](https://owasp.org/www-project-proactive-controls/#div-numbering))  
  L1: ✓ · L2: ✓ · L3: ✓ · CWE: 78

- [ ] **5.3.9** Xác minh rằng ứng dụng bảo vệ chống các cuộc tấn công Local File Inclusion (LFI) hoặc Remote File Inclusion (RFI).  
  L1: ✓ · L2: ✓ · L3: ✓ · CWE: 829

- [ ] **5.3.10** Xác minh rằng ứng dụng bảo vệ chống các cuộc tấn công XPath injection hoặc XML injection. ([C4](https://owasp.org/www-project-proactive-controls/#div-numbering))  
  L1: ✓ · L2: ✓ · L3: ✓ · CWE: 643

- [ ] **5.4.1** Xác minh rằng ứng dụng sử dụng chuỗi an toàn bộ nhớ, sao chép bộ nhớ an toàn hơn và phép toán con trỏ an toàn để phát hiện hoặc ngăn chặn tràn stack, buffer hoặc heap.  
  L1: — · L2: ✓ · L3: ✓ · CWE: 120

- [ ] **5.4.2** Xác minh rằng chuỗi định dạng (format string) không nhận đầu vào có khả năng độc hại, và là hằng số.  
  L1: — · L2: ✓ · L3: ✓ · CWE: 134

- [ ] **5.4.3** Xác minh rằng các kỹ thuật kiểm tra dấu, phạm vi và xác thực đầu vào được sử dụng để ngăn tràn số nguyên.  
  L1: — · L2: ✓ · L3: ✓ · CWE: 190

- [ ] **5.5.1** Xác minh rằng các đối tượng được tuần tự hóa (serialized) sử dụng kiểm tra tính toàn vẹn hoặc được mã hóa để ngăn việc tạo đối tượng độc hại hoặc giả mạo dữ liệu. ([C5](https://owasp.org/www-project-proactive-controls/#div-numbering))  
  L1: ✓ · L2: ✓ · L3: ✓ · CWE: 502

- [ ] **5.5.2** Xác minh rằng ứng dụng giới hạn đúng cách các trình phân tích cú pháp XML chỉ dùng cấu hình hạn chế nhất có thể và bảo đảm các tính năng không an toàn như phân giải thực thể bên ngoài bị vô hiệu hóa để ngăn các cuộc tấn công XML eXternal Entity (XXE).  
  L1: ✓ · L2: ✓ · L3: ✓ · CWE: 611

- [ ] **5.5.3** Xác minh rằng việc giải tuần tự hóa (deserialization) dữ liệu không đáng tin cậy được tránh hoặc được bảo vệ, cả trong mã tùy chỉnh lẫn thư viện bên thứ ba (chẳng hạn các trình phân tích JSON, XML và YAML).  
  L1: ✓ · L2: ✓ · L3: ✓ · CWE: 502

- [ ] **5.5.4** Xác minh rằng khi phân tích JSON trong trình duyệt hoặc backend dựa trên JavaScript, JSON.parse được sử dụng để phân tích tài liệu JSON. Không dùng eval() để phân tích JSON.  
  L1: ✓ · L2: ✓ · L3: ✓ · CWE: 95

## V6 Mật mã lưu trữ

- [ ] **6.1.1** Xác minh rằng dữ liệu riêng tư chịu sự điều chỉnh được lưu trữ ở dạng mã hóa khi ở trạng thái nghỉ (at rest), chẳng hạn Thông tin nhận dạng cá nhân (PII), thông tin cá nhân nhạy cảm, hoặc dữ liệu được đánh giá là có khả năng thuộc phạm vi điều chỉnh của GDPR của EU.  
  L1: — · L2: ✓ · L3: ✓ · CWE: 311

- [ ] **6.1.2** Xác minh rằng dữ liệu sức khỏe chịu sự điều chỉnh được lưu trữ ở dạng mã hóa khi ở trạng thái nghỉ, chẳng hạn hồ sơ y tế, chi tiết thiết bị y tế, hoặc hồ sơ nghiên cứu đã bị giải ẩn danh.  
  L1: — · L2: ✓ · L3: ✓ · CWE: 311

- [ ] **6.1.3** Xác minh rằng dữ liệu tài chính chịu sự điều chỉnh được lưu trữ ở dạng mã hóa khi ở trạng thái nghỉ, chẳng hạn tài khoản tài chính, các khoản vỡ nợ hoặc lịch sử tín dụng, hồ sơ thuế, lịch sử trả lương, người thụ hưởng, hoặc hồ sơ thị trường hay nghiên cứu đã bị giải ẩn danh.  
  L1: — · L2: ✓ · L3: ✓ · CWE: 311

- [ ] **6.2.1** Xác minh rằng tất cả các mô-đun mật mã thất bại một cách an toàn, và các lỗi được xử lý theo cách không cho phép các cuộc tấn công Padding Oracle.  
  L1: ✓ · L2: ✓ · L3: ✓ · CWE: 310

- [ ] **6.2.2** Xác minh rằng sử dụng các thuật toán, chế độ và thư viện mật mã đã được ngành kiểm chứng hoặc được chính phủ phê duyệt, thay vì mật mã tự viết. ([C8](https://owasp.org/www-project-proactive-controls/#div-numbering))  
  L1: — · L2: ✓ · L3: ✓ · CWE: 327

- [ ] **6.2.3** Xác minh rằng vectơ khởi tạo mã hóa, cấu hình mã (cipher) và các chế độ khối được cấu hình an toàn theo khuyến nghị mới nhất.  
  L1: — · L2: ✓ · L3: ✓ · CWE: 326

- [ ] **6.2.4** Xác minh rằng các thuật toán số ngẫu nhiên, mã hóa hoặc băm, độ dài khóa, số vòng, mã (cipher) hoặc chế độ có thể được cấu hình lại, nâng cấp hoặc thay thế bất kỳ lúc nào, để bảo vệ chống lại các sự cố phá vỡ mật mã. ([C8](https://owasp.org/www-project-proactive-controls/#div-numbering))  
  L1: — · L2: ✓ · L3: ✓ · CWE: 326

- [ ] **6.2.5** Xác minh rằng không sử dụng các chế độ khối đã biết là không an toàn (ví dụ ECB, v.v.), các chế độ đệm (padding) (ví dụ PKCS#1 v1.5, v.v.), các mã có kích thước khối nhỏ (ví dụ Triple-DES, Blowfish, v.v.) và các thuật toán băm yếu (ví dụ MD5, SHA1, v.v.), trừ khi cần để tương thích ngược.  
  L1: — · L2: ✓ · L3: ✓ · CWE: 326

- [ ] **6.2.6** Xác minh rằng nonce, vectơ khởi tạo và các số dùng một lần khác không được sử dụng quá một lần với một khóa mã hóa nhất định. Phương pháp sinh phải phù hợp với thuật toán đang dùng.  
  L1: — · L2: ✓ · L3: ✓ · CWE: 326

- [ ] **6.2.7** Xác minh rằng dữ liệu được mã hóa được xác thực thông qua chữ ký, các chế độ mã có xác thực (authenticated cipher mode) hoặc HMAC để bảo đảm bản mã không bị bên không được phép thay đổi.  
  L1: — · L2: — · L3: ✓ · CWE: 326

- [ ] **6.2.8** Xác minh rằng tất cả các phép toán mật mã có thời gian không đổi (constant-time), không có các phép toán 'đoản mạch' (short-circuit) trong so sánh, tính toán hoặc giá trị trả về, để tránh rò rỉ thông tin.  
  L1: — · L2: — · L3: ✓ · CWE: 385

- [ ] **6.3.1** Xác minh rằng tất cả số ngẫu nhiên, tên tệp ngẫu nhiên, GUID ngẫu nhiên và chuỗi ngẫu nhiên được sinh bằng bộ sinh số ngẫu nhiên an toàn về mật mã đã được phê duyệt của mô-đun mật mã, khi các giá trị ngẫu nhiên này nhằm mục đích không thể bị kẻ tấn công đoán ra.  
  L1: — · L2: ✓ · L3: ✓ · CWE: 338

- [ ] **6.3.2** Xác minh rằng các GUID ngẫu nhiên được tạo bằng thuật toán GUID v4 và một Bộ sinh số giả ngẫu nhiên an toàn về mật mã (CSPRNG). Các GUID được tạo bằng bộ sinh số giả ngẫu nhiên khác có thể đoán trước được.  
  L1: — · L2: ✓ · L3: ✓ · CWE: 338

- [ ] **6.3.3** Xác minh rằng các số ngẫu nhiên được tạo với entropy phù hợp ngay cả khi ứng dụng chịu tải nặng, hoặc ứng dụng suy giảm một cách có kiểm soát trong những trường hợp như vậy.  
  L1: — · L2: — · L3: ✓ · CWE: 338

- [ ] **6.4.1** Xác minh rằng một giải pháp quản lý bí mật như key vault được sử dụng để tạo, lưu trữ, kiểm soát truy cập và hủy bí mật một cách an toàn. ([C8](https://owasp.org/www-project-proactive-controls/#div-numbering))  
  L1: — · L2: ✓ · L3: ✓ · CWE: 798

- [ ] **6.4.2** Xác minh rằng vật liệu khóa không bị lộ ra cho ứng dụng mà thay vào đó sử dụng một mô-đun bảo mật cô lập như vault cho các phép toán mật mã. ([C8](https://owasp.org/www-project-proactive-controls/#div-numbering))  
  L1: — · L2: ✓ · L3: ✓ · CWE: 320

## V7 Xử lý lỗi và Ghi nhật ký

- [ ] **7.1.1** Xác minh rằng ứng dụng không ghi nhật ký thông tin xác thực hoặc chi tiết thanh toán. Session token chỉ nên được lưu trong nhật ký ở dạng băm không thể đảo ngược. ([C9, C10](https://owasp.org/www-project-proactive-controls/#div-numbering))  
  L1: ✓ · L2: ✓ · L3: ✓ · CWE: 532

- [ ] **7.1.2** Xác minh rằng ứng dụng không ghi nhật ký các dữ liệu nhạy cảm khác được định nghĩa theo luật quyền riêng tư của địa phương hoặc chính sách bảo mật liên quan. ([C9](https://owasp.org/www-project-proactive-controls/#div-numbering))  
  L1: ✓ · L2: ✓ · L3: ✓ · CWE: 532

- [ ] **7.1.3** Xác minh rằng ứng dụng ghi nhật ký các sự kiện liên quan đến bảo mật, bao gồm các sự kiện xác thực thành công và thất bại, các lỗi kiểm soát truy cập, các lỗi deserialization và các lỗi xác thực đầu vào. ([C5, C7](https://owasp.org/www-project-proactive-controls/#div-numbering))  
  L1: — · L2: ✓ · L3: ✓ · CWE: 778

- [ ] **7.1.4** Xác minh rằng mỗi sự kiện nhật ký bao gồm thông tin cần thiết cho phép điều tra chi tiết dòng thời gian khi một sự kiện xảy ra. ([C9](https://owasp.org/www-project-proactive-controls/#div-numbering))  
  L1: — · L2: ✓ · L3: ✓ · CWE: 778

- [ ] **7.2.1** Xác minh rằng mọi quyết định xác thực đều được ghi nhật ký, mà không lưu session token hoặc mật khẩu nhạy cảm. Điều này nên bao gồm các yêu cầu cùng siêu dữ liệu liên quan cần cho các cuộc điều tra bảo mật.  
  L1: — · L2: ✓ · L3: ✓ · CWE: 778

- [ ] **7.2.2** Xác minh rằng mọi quyết định kiểm soát truy cập có thể được ghi nhật ký và mọi quyết định thất bại đều được ghi nhật ký. Điều này nên bao gồm các yêu cầu cùng siêu dữ liệu liên quan cần cho các cuộc điều tra bảo mật.  
  L1: — · L2: ✓ · L3: ✓ · CWE: 285

- [ ] **7.3.1** Xác minh rằng tất cả các thành phần ghi nhật ký mã hóa dữ liệu phù hợp để ngăn log injection. ([C9](https://owasp.org/www-project-proactive-controls/#div-numbering))  
  L1: — · L2: ✓ · L3: ✓ · CWE: 117

- [ ] **7.3.3** Xác minh rằng nhật ký bảo mật được bảo vệ khỏi truy cập và sửa đổi trái phép. ([C9](https://owasp.org/www-project-proactive-controls/#div-numbering))  
  L1: — · L2: ✓ · L3: ✓ · CWE: 200

- [ ] **7.3.4** Xác minh rằng các nguồn thời gian được đồng bộ về đúng thời gian và múi giờ. Hãy cân nhắc nghiêm túc việc chỉ ghi nhật ký theo UTC nếu các hệ thống mang tính toàn cầu để hỗ trợ phân tích pháp y sau sự cố. ([C9](https://owasp.org/www-project-proactive-controls/#div-numbering))  
  L1: — · L2: ✓ · L3: ✓ · CWE: —

- [ ] **7.4.1** Xác minh rằng một thông báo chung chung được hiển thị khi xảy ra lỗi bất ngờ hoặc lỗi nhạy cảm về bảo mật, có thể kèm một ID duy nhất mà nhân viên hỗ trợ có thể dùng để điều tra. ([C10](https://owasp.org/www-project-proactive-controls/#div-numbering))  
  L1: ✓ · L2: ✓ · L3: ✓ · CWE: 210

- [ ] **7.4.2** Xác minh rằng xử lý ngoại lệ (hoặc cơ chế tương đương về chức năng) được sử dụng xuyên suốt codebase để xử lý các điều kiện lỗi dự kiến và bất ngờ. ([C10](https://owasp.org/www-project-proactive-controls/#div-numbering))  
  L1: — · L2: ✓ · L3: ✓ · CWE: 544

- [ ] **7.4.3** Xác minh rằng một trình xử lý lỗi "phương án cuối cùng" được định nghĩa để bắt tất cả các ngoại lệ không được xử lý. ([C10](https://owasp.org/www-project-proactive-controls/#div-numbering))  
  L1: — · L2: ✓ · L3: ✓ · CWE: 431

## V8 Bảo vệ dữ liệu

- [ ] **8.1.1** Xác minh ứng dụng bảo vệ dữ liệu nhạy cảm không bị lưu đệm (cache) trong các thành phần phía máy chủ như bộ cân bằng tải và bộ nhớ đệm của ứng dụng.  
  L1: — · L2: ✓ · L3: ✓ · CWE: 524

- [ ] **8.1.2** Xác minh mọi bản sao được lưu đệm hoặc tạm thời của dữ liệu nhạy cảm lưu trên máy chủ đều được bảo vệ khỏi truy cập trái phép hoặc được xóa/vô hiệu hóa sau khi người dùng được ủy quyền đã truy cập dữ liệu nhạy cảm đó.  
  L1: — · L2: ✓ · L3: ✓ · CWE: 524

- [ ] **8.1.3** Xác minh ứng dụng giảm thiểu số lượng tham số trong một yêu cầu, chẳng hạn trường ẩn, biến Ajax, cookie và giá trị header.  
  L1: — · L2: ✓ · L3: ✓ · CWE: 233

- [ ] **8.1.4** Xác minh ứng dụng có thể phát hiện và cảnh báo về số lượng yêu cầu bất thường, chẳng hạn theo IP, theo người dùng, tổng số mỗi giờ hoặc mỗi ngày, hoặc bất kỳ tiêu chí nào phù hợp với ứng dụng.  
  L1: — · L2: ✓ · L3: ✓ · CWE: 770

- [ ] **8.1.5** Xác minh việc sao lưu định kỳ dữ liệu quan trọng được thực hiện và việc khôi phục dữ liệu thử nghiệm được tiến hành.  
  L1: — · L2: — · L3: ✓ · CWE: 19

- [ ] **8.1.6** Xác minh các bản sao lưu được lưu trữ an toàn để ngăn dữ liệu bị đánh cắp hoặc bị hỏng.  
  L1: — · L2: — · L3: ✓ · CWE: 19

- [ ] **8.2.1** Xác minh ứng dụng thiết lập đủ các header chống lưu đệm (anti-caching) để dữ liệu nhạy cảm không bị lưu đệm trong các trình duyệt hiện đại.  
  L1: ✓ · L2: ✓ · L3: ✓ · CWE: 525

- [ ] **8.2.2** Xác minh dữ liệu lưu trong bộ nhớ trình duyệt (chẳng hạn localStorage, sessionStorage, IndexedDB hoặc cookie) không chứa dữ liệu nhạy cảm.  
  L1: ✓ · L2: ✓ · L3: ✓ · CWE: 922

- [ ] **8.2.3** Xác minh dữ liệu đã xác thực được xóa khỏi bộ nhớ phía máy khách, chẳng hạn DOM của trình duyệt, sau khi máy khách hoặc phiên kết thúc.  
  L1: ✓ · L2: ✓ · L3: ✓ · CWE: 922

- [ ] **8.3.1** Xác minh dữ liệu nhạy cảm được gửi đến máy chủ trong phần thân (body) hoặc header của thông điệp HTTP, và các tham số query string của bất kỳ phương thức HTTP nào đều không chứa dữ liệu nhạy cảm.  
  L1: ✓ · L2: ✓ · L3: ✓ · CWE: 319

- [ ] **8.3.2** Xác minh người dùng có phương thức để xóa hoặc xuất dữ liệu của mình theo yêu cầu.  
  L1: ✓ · L2: ✓ · L3: ✓ · CWE: 212

- [ ] **8.3.3** Xác minh người dùng được cung cấp ngôn ngữ rõ ràng về việc thu thập và sử dụng thông tin cá nhân do họ cung cấp, và người dùng đã đồng ý chủ động (opt-in) cho việc sử dụng dữ liệu đó trước khi dữ liệu được sử dụng theo bất kỳ cách nào.  
  L1: ✓ · L2: ✓ · L3: ✓ · CWE: 285

- [ ] **8.3.4** Xác minh mọi dữ liệu nhạy cảm do ứng dụng tạo ra và xử lý đã được xác định, và bảo đảm có chính sách về cách xử lý dữ liệu nhạy cảm. ([C8](https://owasp.org/www-project-proactive-controls/#div-numbering))  
  L1: ✓ · L2: ✓ · L3: ✓ · CWE: 200

- [ ] **8.3.5** Xác minh việc truy cập dữ liệu nhạy cảm được kiểm toán (không ghi nhật ký chính dữ liệu nhạy cảm đó), nếu dữ liệu được thu thập theo các chỉ thị bảo vệ dữ liệu liên quan hoặc khi yêu cầu ghi nhật ký truy cập.  
  L1: — · L2: ✓ · L3: ✓ · CWE: 532

- [ ] **8.3.6** Xác minh thông tin nhạy cảm trong bộ nhớ được ghi đè ngay khi không còn cần thiết, bằng số không hoặc dữ liệu ngẫu nhiên, nhằm giảm thiểu các cuộc tấn công trích xuất bộ nhớ (memory dumping).  
  L1: — · L2: ✓ · L3: ✓ · CWE: 226

- [ ] **8.3.7** Xác minh thông tin nhạy cảm hoặc riêng tư bắt buộc phải mã hóa được mã hóa bằng các thuật toán đã được phê duyệt, đảm bảo cả tính bí mật và tính toàn vẹn. ([C8](https://owasp.org/www-project-proactive-controls/#div-numbering))  
  L1: — · L2: ✓ · L3: ✓ · CWE: 327

- [ ] **8.3.8** Xác minh thông tin cá nhân nhạy cảm chịu sự phân loại lưu giữ dữ liệu, sao cho dữ liệu cũ hoặc lỗi thời được xóa tự động, theo lịch trình, hoặc khi tình huống yêu cầu.  
  L1: — · L2: ✓ · L3: ✓ · CWE: 285

## V9 Truyền thông

- [ ] **9.1.1** Xác minh TLS được sử dụng cho mọi kết nối của máy khách, và không quay lui (fall back) về truyền thông không an toàn hoặc không mã hóa. ([C8](https://owasp.org/www-project-proactive-controls/#div-numbering))  
  L1: ✓ · L2: ✓ · L3: ✓ · CWE: 319

- [ ] **9.1.2** Xác minh, bằng các công cụ kiểm thử TLS cập nhật, rằng chỉ các bộ mã hóa (cipher suite) mạnh được bật, và các cipher suite mạnh nhất được đặt ưu tiên.  
  L1: ✓ · L2: ✓ · L3: ✓ · CWE: 326

- [ ] **9.1.3** Xác minh chỉ các phiên bản giao thức TLS mới nhất được khuyến nghị được bật, chẳng hạn TLS 1.2 và TLS 1.3. Phiên bản mới nhất của giao thức TLS nên là lựa chọn ưu tiên.  
  L1: ✓ · L2: ✓ · L3: ✓ · CWE: 326

- [ ] **9.2.1** Xác minh các kết nối đến và đi từ máy chủ sử dụng chứng chỉ TLS tin cậy. Khi dùng chứng chỉ do nội bộ tạo ra hoặc tự ký, máy chủ phải được cấu hình chỉ tin cậy các CA nội bộ cụ thể và các chứng chỉ tự ký cụ thể. Tất cả các chứng chỉ khác phải bị từ chối.  
  L1: — · L2: ✓ · L3: ✓ · CWE: 295

- [ ] **9.2.2** Xác minh truyền thông được mã hóa, chẳng hạn TLS, được sử dụng cho mọi kết nối đến và đi, bao gồm cổng quản trị, giám sát, xác thực, lệnh gọi API hoặc web service, cơ sở dữ liệu, đám mây, serverless, mainframe, và các kết nối bên ngoài và đối tác. Máy chủ không được quay lui về các giao thức không an toàn hoặc không mã hóa.  
  L1: — · L2: ✓ · L3: ✓ · CWE: 319

- [ ] **9.2.3** Xác minh mọi kết nối được mã hóa đến các hệ thống bên ngoài có liên quan đến thông tin hoặc chức năng nhạy cảm đều được xác thực.  
  L1: — · L2: ✓ · L3: ✓ · CWE: 287

- [ ] **9.2.4** Xác minh việc thu hồi chứng chỉ phù hợp, chẳng hạn OCSP Stapling (Online Certificate Status Protocol), được bật và cấu hình.  
  L1: — · L2: ✓ · L3: ✓ · CWE: 299

- [ ] **9.2.5** Xác minh các lỗi kết nối TLS phía backend được ghi nhật ký.  
  L1: — · L2: — · L3: ✓ · CWE: 544

## V10 Mã độc

- [ ] **10.1.1** Xác minh đang sử dụng một công cụ phân tích mã có thể phát hiện mã có khả năng độc hại, chẳng hạn các hàm thời gian, thao tác tệp không an toàn và kết nối mạng.  
  L1: — · L2: — · L3: ✓ · CWE: 749

- [ ] **10.2.1** Xác minh mã nguồn ứng dụng và các thư viện của bên thứ ba không chứa khả năng phone home hoặc thu thập dữ liệu trái phép. Khi chức năng như vậy tồn tại, phải xin phép người dùng cho nó hoạt động trước khi thu thập bất kỳ dữ liệu nào.  
  L1: — · L2: ✓ · L3: ✓ · CWE: 359

- [ ] **10.2.2** Xác minh ứng dụng không yêu cầu các quyền không cần thiết hoặc quá mức đối với các tính năng hoặc cảm biến liên quan đến quyền riêng tư, chẳng hạn danh bạ, camera, micrô hoặc vị trí.  
  L1: — · L2: ✓ · L3: ✓ · CWE: 272

- [ ] **10.2.3** Xác minh mã nguồn ứng dụng và các thư viện của bên thứ ba không chứa cửa hậu, chẳng hạn các tài khoản hoặc khóa được mã hóa cứng (hard-coded) hoặc bổ sung không được tài liệu hóa, làm rối mã (code obfuscation), các khối nhị phân không được tài liệu hóa, rootkit, hoặc chống gỡ lỗi, các tính năng gỡ lỗi không an toàn, hoặc các chức năng lỗi thời, không an toàn hoặc ẩn khác có thể bị lợi dụng với mục đích xấu nếu bị phát hiện.  
  L1: — · L2: — · L3: ✓ · CWE: 507

- [ ] **10.2.4** Xác minh mã nguồn ứng dụng và các thư viện của bên thứ ba không chứa bom hẹn giờ bằng cách tìm kiếm các hàm liên quan đến ngày và giờ.  
  L1: — · L2: — · L3: ✓ · CWE: 511

- [ ] **10.2.5** Xác minh mã nguồn ứng dụng và các thư viện của bên thứ ba không chứa mã độc, chẳng hạn tấn công salami, vượt qua logic (logic bypass) hoặc bom logic (logic bomb).  
  L1: — · L2: — · L3: ✓ · CWE: 511

- [ ] **10.2.6** Xác minh mã nguồn ứng dụng và các thư viện của bên thứ ba không chứa Easter egg hoặc bất kỳ chức năng có khả năng không mong muốn nào khác.  
  L1: — · L2: — · L3: ✓ · CWE: 507

- [ ] **10.3.1** Xác minh rằng nếu ứng dụng có tính năng tự động cập nhật ở máy khách hoặc máy chủ, các bản cập nhật phải được lấy qua kênh an toàn và được ký số. Mã cập nhật phải xác thực chữ ký số của bản cập nhật trước khi cài đặt hoặc thực thi bản cập nhật.  
  L1: ✓ · L2: ✓ · L3: ✓ · CWE: 16

- [ ] **10.3.2** Xác minh ứng dụng áp dụng các biện pháp bảo vệ tính toàn vẹn, chẳng hạn ký mã (code signing) hoặc subresource integrity. Ứng dụng không được tải hoặc thực thi mã từ các nguồn không đáng tin cậy, chẳng hạn tải các include, module, plugin, mã hoặc thư viện từ các nguồn không đáng tin cậy hoặc từ Internet.  
  L1: ✓ · L2: ✓ · L3: ✓ · CWE: 353

- [ ] **10.3.3** Xác minh ứng dụng có biện pháp bảo vệ khỏi chiếm quyền tên miền phụ nếu ứng dụng dựa vào các bản ghi DNS hoặc tên miền phụ DNS, chẳng hạn tên miền đã hết hạn, con trỏ DNS hoặc CNAME lỗi thời, các dự án đã hết hạn trên kho mã nguồn công khai, hoặc các API đám mây tạm thời, hàm serverless, hoặc storage bucket (*autogen-bucket-id*.cloud.example.com) hay tương tự. Các biện pháp bảo vệ có thể bao gồm việc bảo đảm các tên DNS mà ứng dụng sử dụng được kiểm tra định kỳ về việc hết hạn hoặc thay đổi.  
  L1: ✓ · L2: ✓ · L3: ✓ · CWE: 350

## V11 Logic nghiệp vụ

- [ ] **11.1.1** Xác minh ứng dụng chỉ xử lý các luồng logic nghiệp vụ của cùng một người dùng theo đúng thứ tự các bước tuần tự và không bỏ qua bước nào.  
  L1: ✓ · L2: ✓ · L3: ✓ · CWE: 841

- [ ] **11.1.2** Xác minh ứng dụng chỉ xử lý các luồng logic nghiệp vụ mà mọi bước được xử lý trong khoảng thời gian thực tế của con người, nghĩa là các giao dịch không được gửi quá nhanh.  
  L1: ✓ · L2: ✓ · L3: ✓ · CWE: 799

- [ ] **11.1.3** Xác minh ứng dụng có các giới hạn phù hợp cho các hành động hoặc giao dịch nghiệp vụ cụ thể và được thực thi đúng trên cơ sở từng người dùng.  
  L1: ✓ · L2: ✓ · L3: ✓ · CWE: 770

- [ ] **11.1.4** Xác minh ứng dụng có các biện pháp kiểm soát chống tự động hóa (anti-automation) để bảo vệ chống các lệnh gọi quá mức, chẳng hạn rút trích dữ liệu hàng loạt, các yêu cầu logic nghiệp vụ, tải tệp lên, hoặc các cuộc tấn công từ chối dịch vụ.  
  L1: ✓ · L2: ✓ · L3: ✓ · CWE: 770

- [ ] **11.1.5** Xác minh ứng dụng có các giới hạn hoặc cơ chế kiểm tra hợp lệ về logic nghiệp vụ để bảo vệ chống các rủi ro hoặc mối đe dọa nghiệp vụ có khả năng xảy ra, được xác định bằng mô hình hóa mối đe dọa hoặc các phương pháp tương tự.  
  L1: ✓ · L2: ✓ · L3: ✓ · CWE: 841

- [ ] **11.1.6** Xác minh ứng dụng không gặp các vấn đề "Time Of Check to Time Of Use" (TOCTOU) hoặc các điều kiện chạy đua (race condition) khác đối với các thao tác nhạy cảm.  
  L1: — · L2: ✓ · L3: ✓ · CWE: 367

- [ ] **11.1.7** Xác minh ứng dụng giám sát các sự kiện hoặc hoạt động bất thường từ góc độ logic nghiệp vụ. Ví dụ, các nỗ lực thực hiện hành động sai thứ tự hoặc các hành động mà người dùng bình thường sẽ không bao giờ thử. ([C9](https://owasp.org/www-project-proactive-controls/#div-numbering))  
  L1: — · L2: ✓ · L3: ✓ · CWE: 754

- [ ] **11.1.8** Xác minh ứng dụng có cảnh báo có thể cấu hình khi phát hiện các cuộc tấn công tự động hoặc hoạt động bất thường.  
  L1: — · L2: ✓ · L3: ✓ · CWE: 390

## V12 Tệp và Tài nguyên

- [ ] **12.1.1** Xác minh ứng dụng không chấp nhận các tệp lớn có thể làm đầy bộ nhớ lưu trữ hoặc gây ra từ chối dịch vụ.  
  L1: ✓ · L2: ✓ · L3: ✓ · CWE: 400

- [ ] **12.1.2** Xác minh ứng dụng kiểm tra các tệp nén (ví dụ zip, gz, docx, odt) đối chiếu với dung lượng tối đa cho phép sau giải nén và số lượng tệp tối đa trước khi giải nén tệp.  
  L1: — · L2: ✓ · L3: ✓ · CWE: 409

- [ ] **12.1.3** Xác minh rằng hạn ngạch dung lượng tệp và số lượng tệp tối đa cho mỗi người dùng được thực thi để bảo đảm một người dùng đơn lẻ không thể làm đầy bộ nhớ lưu trữ bằng quá nhiều tệp hoặc các tệp quá lớn.  
  L1: — · L2: ✓ · L3: ✓ · CWE: 770

- [ ] **12.2.1** Xác minh rằng các tệp có nguồn gốc từ các nguồn không đáng tin cậy được kiểm tra hợp lệ là đúng loại mong đợi dựa trên nội dung của tệp.  
  L1: — · L2: ✓ · L3: ✓ · CWE: 434

- [ ] **12.3.1** Xác minh rằng siêu dữ liệu tên tệp do người dùng gửi không được hệ thống tệp của hệ thống hoặc framework sử dụng trực tiếp và một API URL được sử dụng để bảo vệ chống path traversal.  
  L1: ✓ · L2: ✓ · L3: ✓ · CWE: 22

- [ ] **12.3.2** Xác minh rằng siêu dữ liệu tên tệp do người dùng gửi được kiểm tra hợp lệ hoặc bị bỏ qua để ngăn chặn việc tiết lộ, tạo, cập nhật hoặc xóa các tệp cục bộ (LFI).  
  L1: ✓ · L2: ✓ · L3: ✓ · CWE: 73

- [ ] **12.3.3** Xác minh rằng siêu dữ liệu tên tệp do người dùng gửi được kiểm tra hợp lệ hoặc bị bỏ qua để ngăn chặn việc tiết lộ hoặc thực thi các tệp từ xa thông qua các cuộc tấn công Remote File Inclusion (RFI) hoặc Server-side Request Forgery (SSRF).  
  L1: ✓ · L2: ✓ · L3: ✓ · CWE: 98

- [ ] **12.3.4** Xác minh rằng ứng dụng bảo vệ chống Reflective File Download (RFD) bằng cách kiểm tra hợp lệ hoặc bỏ qua các tên tệp do người dùng gửi trong JSON, JSONP hoặc tham số URL, tiêu đề phản hồi Content-Type phải được đặt là text/plain, và tiêu đề Content-Disposition phải có tên tệp cố định.  
  L1: ✓ · L2: ✓ · L3: ✓ · CWE: 641

- [ ] **12.3.5** Xác minh rằng siêu dữ liệu tệp không đáng tin cậy không được sử dụng trực tiếp với API hoặc thư viện hệ thống, để bảo vệ chống OS command injection.  
  L1: ✓ · L2: ✓ · L3: ✓ · CWE: 78

- [ ] **12.3.6** Xác minh rằng ứng dụng không nhúng và thực thi chức năng từ các nguồn không đáng tin cậy, chẳng hạn mạng phân phối nội dung (CDN) chưa được xác minh, thư viện JavaScript, thư viện node npm, hoặc DLL phía máy chủ.  
  L1: — · L2: ✓ · L3: ✓ · CWE: 829

- [ ] **12.4.1** Xác minh rằng các tệp có nguồn gốc từ các nguồn không đáng tin cậy được lưu trữ bên ngoài web root, với quyền hạn bị giới hạn.  
  L1: ✓ · L2: ✓ · L3: ✓ · CWE: 552

- [ ] **12.4.2** Xác minh rằng các tệp có nguồn gốc từ các nguồn không đáng tin cậy được quét bằng phần mềm diệt virus để ngăn chặn việc tải lên và phân phối nội dung độc hại đã biết.  
  L1: ✓ · L2: ✓ · L3: ✓ · CWE: 509

- [ ] **12.5.1** Xác minh rằng tầng web được cấu hình để chỉ phục vụ các tệp có phần mở rộng cụ thể nhằm ngăn chặn rò rỉ thông tin và mã nguồn ngoài ý muốn. Ví dụ, các tệp sao lưu (ví dụ .bak), tệp làm việc tạm thời (ví dụ .swp), tệp nén (.zip, .tar.gz, v.v.) và các phần mở rộng khác thường được trình soạn thảo sử dụng phải bị chặn trừ khi cần thiết.  
  L1: ✓ · L2: ✓ · L3: ✓ · CWE: 552

- [ ] **12.5.2** Xác minh rằng các yêu cầu trực tiếp đến các tệp đã tải lên sẽ không bao giờ được thực thi như nội dung HTML/JavaScript.  
  L1: ✓ · L2: ✓ · L3: ✓ · CWE: 434

- [ ] **12.6.1** Xác minh rằng máy chủ web hoặc máy chủ ứng dụng được cấu hình với danh sách cho phép (allow list) các tài nguyên hoặc hệ thống mà máy chủ có thể gửi yêu cầu tới hoặc tải dữ liệu/tệp từ đó.  
  L1: ✓ · L2: ✓ · L3: ✓ · CWE: 918

## V13 API và Dịch vụ Web

- [ ] **13.1.1** Xác minh rằng tất cả các thành phần của ứng dụng sử dụng cùng các bộ mã hóa (encoding) và bộ phân tích cú pháp (parser) để tránh các cuộc tấn công phân tích cú pháp khai thác sự khác biệt trong cách xử lý URI hoặc tệp, vốn có thể được dùng trong các cuộc tấn công SSRF và RFI.  
  L1: ✓ · L2: ✓ · L3: ✓ · CWE: 116

- [ ] **13.1.3** Xác minh các URL của API không để lộ thông tin nhạy cảm, chẳng hạn khóa API, token phiên, v.v.  
  L1: ✓ · L2: ✓ · L3: ✓ · CWE: 598

- [ ] **13.1.4** Xác minh rằng các quyết định phân quyền được đưa ra ở cả cấp URI, được thực thi bằng bảo mật lập trình hoặc khai báo tại controller hoặc router, và ở cấp tài nguyên, được thực thi bằng quyền hạn dựa trên mô hình.  
  L1: — · L2: ✓ · L3: ✓ · CWE: 285

- [ ] **13.1.5** Xác minh rằng các yêu cầu chứa loại nội dung (content type) không mong đợi hoặc bị thiếu bị từ chối với các tiêu đề phù hợp (mã trạng thái phản hồi HTTP 406 Unacceptable hoặc 415 Unsupported Media Type).  
  L1: — · L2: ✓ · L3: ✓ · CWE: 434

- [ ] **13.2.1** Xác minh rằng các phương thức HTTP RESTful được bật là lựa chọn hợp lệ cho người dùng hoặc hành động, chẳng hạn ngăn người dùng thông thường sử dụng DELETE hoặc PUT trên API hoặc tài nguyên được bảo vệ.  
  L1: ✓ · L2: ✓ · L3: ✓ · CWE: 650

- [ ] **13.2.2** Xác minh rằng việc kiểm tra hợp lệ bằng JSON schema được áp dụng và được xác minh trước khi chấp nhận đầu vào.  
  L1: ✓ · L2: ✓ · L3: ✓ · CWE: 20

- [ ] **13.2.3** Xác minh rằng các dịch vụ web RESTful sử dụng cookie được bảo vệ khỏi Cross-Site Request Forgery bằng ít nhất một hoặc nhiều biện pháp sau: mẫu double submit cookie, CSRF nonce, hoặc kiểm tra tiêu đề yêu cầu Origin.  
  L1: ✓ · L2: ✓ · L3: ✓ · CWE: 352

- [ ] **13.2.5** Xác minh rằng các dịch vụ REST kiểm tra tường minh Content-Type đến là loại mong đợi, chẳng hạn application/xml hoặc application/json.  
  L1: — · L2: ✓ · L3: ✓ · CWE: 436

- [ ] **13.2.6** Xác minh rằng các tiêu đề thông điệp và payload là đáng tin cậy và không bị sửa đổi trong quá trình truyền. Yêu cầu mã hóa mạnh cho việc truyền tải (chỉ TLS) có thể đủ trong nhiều trường hợp vì nó cung cấp cả bảo vệ tính bảo mật và tính toàn vẹn. Chữ ký số theo từng thông điệp có thể cung cấp thêm mức đảm bảo bên cạnh các biện pháp bảo vệ ở tầng truyền tải cho các ứng dụng có yêu cầu bảo mật cao, nhưng đi kèm độ phức tạp và rủi ro bổ sung cần cân nhắc so với lợi ích.  
  L1: — · L2: ✓ · L3: ✓ · CWE: 345

- [ ] **13.3.1** Xác minh rằng việc kiểm tra hợp lệ bằng XSD schema được thực hiện để bảo đảm tài liệu XML có cấu trúc đúng, sau đó kiểm tra hợp lệ từng trường đầu vào trước khi bất kỳ xử lý nào đối với dữ liệu đó diễn ra.  
  L1: ✓ · L2: ✓ · L3: ✓ · CWE: 20

- [ ] **13.3.2** Xác minh rằng payload của thông điệp được ký bằng WS-Security để bảo đảm việc truyền tải đáng tin cậy giữa máy khách và dịch vụ.  
  L1: — · L2: ✓ · L3: ✓ · CWE: 345

- [ ] **13.4.1** Xác minh rằng danh sách cho phép truy vấn (query allow list) hoặc sự kết hợp giữa giới hạn độ sâu và giới hạn số lượng được sử dụng để ngăn chặn từ chối dịch vụ (DoS) đối với GraphQL hoặc biểu thức tầng dữ liệu do các truy vấn lồng nhau tốn kém. Đối với các kịch bản nâng cao hơn, nên sử dụng phân tích chi phí truy vấn.  
  L1: — · L2: ✓ · L3: ✓ · CWE: 770

- [ ] **13.4.2** Xác minh rằng logic phân quyền của GraphQL hoặc tầng dữ liệu khác nên được triển khai ở tầng logic nghiệp vụ thay vì tầng GraphQL.  
  L1: — · L2: ✓ · L3: ✓ · CWE: 285

## V14 Cấu hình

- [ ] **14.1.1** Xác minh rằng các quy trình build và triển khai ứng dụng được thực hiện một cách an toàn và có thể lặp lại, chẳng hạn tự động hóa CI / CD, quản lý cấu hình tự động, và các script triển khai tự động.  
  L1: — · L2: ✓ · L3: ✓ · CWE: —

- [ ] **14.1.2** Xác minh rằng các cờ trình biên dịch (compiler flags) được cấu hình để bật tất cả các biện pháp bảo vệ và cảnh báo tràn bộ đệm (buffer overflow) hiện có, bao gồm ngẫu nhiên hóa stack, ngăn thực thi dữ liệu (data execution prevention), và làm hỏng build nếu phát hiện các thao tác con trỏ, bộ nhớ, chuỗi định dạng, số nguyên hoặc chuỗi không an toàn.  
  L1: — · L2: ✓ · L3: ✓ · CWE: 120

- [ ] **14.1.3** Xác minh rằng cấu hình máy chủ được củng cố theo khuyến nghị của máy chủ ứng dụng và các framework đang sử dụng.  
  L1: — · L2: ✓ · L3: ✓ · CWE: 16

- [ ] **14.1.4** Xác minh rằng ứng dụng, cấu hình và tất cả các phụ thuộc có thể được triển khai lại bằng các script triển khai tự động, được xây dựng từ một runbook đã được tài liệu hóa và kiểm thử trong một khoảng thời gian hợp lý, hoặc được khôi phục từ bản sao lưu kịp thời.  
  L1: — · L2: ✓ · L3: ✓ · CWE: —

- [ ] **14.1.5** Xác minh rằng các quản trị viên được ủy quyền có thể xác minh tính toàn vẹn của tất cả các cấu hình liên quan đến bảo mật để phát hiện sự can thiệp.  
  L1: — · L2: — · L3: ✓ · CWE: —

- [ ] **14.2.1** Xác minh rằng tất cả các thành phần đều được cập nhật, tốt nhất là sử dụng công cụ kiểm tra phụ thuộc trong quá trình build hoặc biên dịch. ([C2](https://owasp.org/www-project-proactive-controls/#div-numbering))  
  L1: ✓ · L2: ✓ · L3: ✓ · CWE: 1026

- [ ] **14.2.2** Xác minh rằng tất cả các tính năng, tài liệu, ứng dụng mẫu và cấu hình không cần thiết đều được gỡ bỏ.  
  L1: ✓ · L2: ✓ · L3: ✓ · CWE: 1002

- [ ] **14.2.3** Xác minh rằng nếu các tài sản của ứng dụng, chẳng hạn thư viện JavaScript, CSS hoặc web font, được lưu trữ bên ngoài trên Mạng phân phối nội dung (CDN) hoặc nhà cung cấp bên ngoài, thì Subresource Integrity (SRI) được sử dụng để xác thực tính toàn vẹn của tài sản.  
  L1: ✓ · L2: ✓ · L3: ✓ · CWE: 829

- [ ] **14.2.4** Xác minh rằng các thành phần bên thứ ba đến từ các kho (repository) được xác định trước, đáng tin cậy và được duy trì liên tục. ([C2](https://owasp.org/www-project-proactive-controls/#div-numbering))  
  L1: — · L2: ✓ · L3: ✓ · CWE: 829

- [ ] **14.2.5** Xác minh rằng một Software Bill of Materials (SBOM) được duy trì cho tất cả các thư viện bên thứ ba đang sử dụng. ([C2](https://owasp.org/www-project-proactive-controls/#div-numbering))  
  L1: — · L2: ✓ · L3: ✓ · CWE: —

- [ ] **14.2.6** Xác minh rằng bề mặt tấn công được giảm bằng cách đặt các thư viện bên thứ ba vào sandbox hoặc đóng gói chúng để chỉ phơi bày hành vi cần thiết cho ứng dụng. ([C2](https://owasp.org/www-project-proactive-controls/#div-numbering))  
  L1: — · L2: ✓ · L3: ✓ · CWE: 265

- [ ] **14.3.2** Xác minh rằng các chế độ gỡ lỗi của máy chủ web hoặc máy chủ ứng dụng và của framework ứng dụng bị vô hiệu hóa trong production để loại bỏ các tính năng gỡ lỗi, console dành cho nhà phát triển và các tiết lộ bảo mật ngoài ý muốn.  
  L1: ✓ · L2: ✓ · L3: ✓ · CWE: 497

- [ ] **14.3.3** Xác minh rằng các tiêu đề HTTP hoặc bất kỳ phần nào của phản hồi HTTP không để lộ thông tin phiên bản chi tiết của các thành phần hệ thống.  
  L1: ✓ · L2: ✓ · L3: ✓ · CWE: 200

- [ ] **14.4.1** Xác minh rằng mọi phản hồi HTTP đều chứa tiêu đề Content-Type. Đồng thời chỉ định một bộ ký tự an toàn (ví dụ UTF-8, ISO-8859-1) nếu loại nội dung là text/*, /+xml và application/xml. Nội dung phải khớp với tiêu đề Content-Type được cung cấp.  
  L1: ✓ · L2: ✓ · L3: ✓ · CWE: 173

- [ ] **14.4.2** Xác minh rằng tất cả các phản hồi API đều chứa tiêu đề Content-Disposition: attachment; filename="api.json" (hoặc tên tệp phù hợp khác cho loại nội dung).  
  L1: ✓ · L2: ✓ · L3: ✓ · CWE: 116

- [ ] **14.4.3** Xác minh rằng có tiêu đề phản hồi Content Security Policy (CSP) giúp giảm thiểu tác động của các cuộc tấn công XSS như các lỗ hổng chèn HTML, DOM, JSON và JavaScript.  
  L1: ✓ · L2: ✓ · L3: ✓ · CWE: 1021

- [ ] **14.4.4** Xác minh rằng tất cả các phản hồi đều chứa tiêu đề X-Content-Type-Options: nosniff.  
  L1: ✓ · L2: ✓ · L3: ✓ · CWE: 116

- [ ] **14.4.5** Xác minh rằng tiêu đề Strict-Transport-Security được đưa vào tất cả các phản hồi và cho tất cả các tên miền phụ, chẳng hạn Strict-Transport-Security: max-age=15724800; includeSubdomains.  
  L1: ✓ · L2: ✓ · L3: ✓ · CWE: 523

- [ ] **14.4.6** Xác minh rằng tiêu đề Referrer-Policy phù hợp được đưa vào để tránh để lộ thông tin nhạy cảm trong URL qua tiêu đề Referer cho các bên không đáng tin cậy.  
  L1: ✓ · L2: ✓ · L3: ✓ · CWE: 116

- [ ] **14.4.7** Xác minh rằng nội dung của ứng dụng web mặc định không thể được nhúng vào trang web của bên thứ ba và việc nhúng các tài nguyên cụ thể chỉ được cho phép khi cần thiết bằng cách sử dụng các tiêu đề phản hồi Content-Security-Policy: frame-ancestors và X-Frame-Options phù hợp.  
  L1: ✓ · L2: ✓ · L3: ✓ · CWE: 1021

- [ ] **14.5.1** Xác minh rằng máy chủ ứng dụng chỉ chấp nhận các phương thức HTTP mà ứng dụng/API đang sử dụng, bao gồm cả OPTIONS pre-flight, và ghi nhật ký/cảnh báo đối với bất kỳ yêu cầu nào không hợp lệ với ngữ cảnh ứng dụng.  
  L1: ✓ · L2: ✓ · L3: ✓ · CWE: 749

- [ ] **14.5.2** Xác minh rằng tiêu đề Origin được cung cấp không được sử dụng cho các quyết định xác thực hoặc kiểm soát truy cập, vì tiêu đề Origin có thể dễ dàng bị kẻ tấn công thay đổi.  
  L1: ✓ · L2: ✓ · L3: ✓ · CWE: 346

- [ ] **14.5.3** Xác minh rằng tiêu đề Access-Control-Allow-Origin của Cross-Origin Resource Sharing (CORS) sử dụng danh sách cho phép nghiêm ngặt gồm các tên miền và tên miền phụ đáng tin cậy để đối chiếu và không hỗ trợ origin "null".  
  L1: ✓ · L2: ✓ · L3: ✓ · CWE: 346

- [ ] **14.5.4** Xác minh rằng các tiêu đề HTTP do proxy đáng tin cậy hoặc các thiết bị SSO thêm vào, chẳng hạn bearer token, được ứng dụng xác thực.  
  L1: — · L2: ✓ · L3: ✓ · CWE: 306

## Phụ lục C: Các yêu cầu xác minh Internet of Things (Internet of Things Verification Requirements)

- [ ] **C.1** Xác minh rằng các giao diện gỡ lỗi tầng ứng dụng như USB, UART và các biến thể nối tiếp khác bị vô hiệu hóa hoặc được bảo vệ bằng mật khẩu phức tạp.  
  L1: ✓ · L2: ✓ · L3: ✓ · Từ phiên bản: 4.0

- [ ] **C.2** Xác minh rằng khóa mật mã và chứng chỉ là duy nhất cho từng thiết bị.  
  L1: ✓ · L2: ✓ · L3: ✓ · Từ phiên bản: 4.0

- [ ] **C.3** Xác minh rằng các biện pháp bảo vệ bộ nhớ như ASLR và DEP được hệ điều hành nhúng/IoT bật, nếu áp dụng được.  
  L1: ✓ · L2: ✓ · L3: ✓ · Từ phiên bản: 4.0

- [ ] **C.4** Xác minh rằng các giao diện gỡ lỗi trên chip như JTAG hoặc SWD bị vô hiệu hóa hoặc cơ chế bảo vệ sẵn có được bật và cấu hình phù hợp.  
  L1: ✓ · L2: ✓ · L3: ✓ · Từ phiên bản: 4.0

- [ ] **C.5** Xác minh rằng thực thi tin cậy (trusted execution) được triển khai và bật, nếu SoC hoặc CPU của thiết bị hỗ trợ.  
  L1: ✓ · L2: ✓ · L3: ✓ · Từ phiên bản: 4.0

- [ ] **C.6** Xác minh rằng dữ liệu nhạy cảm, khóa riêng và chứng chỉ được lưu trữ an toàn trong Secure Element, TPM, TEE (Trusted Execution Environment), hoặc được bảo vệ bằng mật mã mạnh.  
  L1: ✓ · L2: ✓ · L3: ✓ · Từ phiên bản: 4.0

- [ ] **C.7** Xác minh rằng các ứng dụng firmware bảo vệ dữ liệu đang truyền (data-in-transit) bằng transport layer security.  
  L1: ✓ · L2: ✓ · L3: ✓ · Từ phiên bản: 4.0

- [ ] **C.8** Xác minh rằng các ứng dụng firmware kiểm tra chữ ký số của các kết nối máy chủ.  
  L1: ✓ · L2: ✓ · L3: ✓ · Từ phiên bản: 4.0

- [ ] **C.9** Xác minh rằng các kênh truyền thông không dây được xác thực hai chiều (mutual authentication).  
  L1: ✓ · L2: ✓ · L3: ✓ · Từ phiên bản: 4.0

- [ ] **C.10** Xác minh rằng truyền thông không dây được gửi qua kênh được mã hóa.  
  L1: ✓ · L2: ✓ · L3: ✓ · Từ phiên bản: 4.0

- [ ] **C.11** Xác minh rằng mọi việc sử dụng các hàm C bị cấm đã được thay bằng các hàm an toàn tương đương phù hợp.  
  L1: ✓ · L2: ✓ · L3: ✓ · Từ phiên bản: 4.0

- [ ] **C.12** Xác minh rằng mỗi firmware duy trì một bảng kê vật liệu phần mềm (software bill of materials) liệt kê các thành phần bên thứ ba, phiên bản và các lỗ hổng đã được công bố.  
  L1: ✓ · L2: ✓ · L3: ✓ · Từ phiên bản: 4.0

- [ ] **C.13** Xác minh rằng toàn bộ mã, bao gồm tệp nhị phân, thư viện, framework của bên thứ ba, được rà soát để tìm thông tin xác thực được mã hóa cứng (backdoor).  
  L1: ✓ · L2: ✓ · L3: ✓ · Từ phiên bản: 4.0

- [ ] **C.14** Xác minh rằng các thành phần ứng dụng và firmware không dễ bị OS Command Injection thông qua việc gọi các shell command wrapper, script, hoặc có biện pháp kiểm soát an toàn ngăn chặn OS Command Injection.  
  L1: ✓ · L2: ✓ · L3: ✓ · Từ phiên bản: 4.0

- [ ] **C.15** Xác minh rằng các ứng dụng firmware ghim (pin) chữ ký số vào (các) máy chủ tin cậy.  
  L1: — · L2: ✓ · L3: ✓ · Từ phiên bản: 4.0

- [ ] **C.16** Xác minh có các tính năng chống giả mạo vật lý (tamper resistance) và/hoặc phát hiện giả mạo (tamper detection).  
  L1: — · L2: ✓ · L3: ✓ · Từ phiên bản: 4.0

- [ ] **C.17** Xác minh rằng mọi công nghệ bảo vệ sở hữu trí tuệ do nhà sản xuất chip cung cấp đều được bật.  
  L1: — · L2: ✓ · L3: ✓ · Từ phiên bản: 4.0

- [ ] **C.18** Xác minh có các biện pháp kiểm soát an toàn nhằm cản trở việc dịch ngược firmware (ví dụ: loại bỏ các ký hiệu gỡ lỗi chi tiết).  
  L1: — · L2: ✓ · L3: ✓ · Từ phiên bản: 4.0

- [ ] **C.19** Xác minh rằng thiết bị kiểm tra chữ ký của boot image trước khi nạp.  
  L1: — · L2: ✓ · L3: ✓ · Từ phiên bản: 4.0

- [ ] **C.20** Xác minh rằng quy trình cập nhật firmware không dễ bị tấn công time-of-check so với time-of-use.  
  L1: — · L2: ✓ · L3: ✓ · Từ phiên bản: 4.0

- [ ] **C.21** Xác minh rằng thiết bị dùng ký mã (code signing) và kiểm tra các tệp nâng cấp firmware trước khi cài đặt.  
  L1: — · L2: ✓ · L3: ✓ · Từ phiên bản: 4.0

- [ ] **C.22** Xác minh rằng thiết bị không thể bị hạ cấp xuống các phiên bản cũ (anti-rollback) của firmware hợp lệ.  
  L1: — · L2: ✓ · L3: ✓ · Từ phiên bản: 4.0

- [ ] **C.23** Xác minh việc sử dụng bộ sinh số giả ngẫu nhiên an toàn về mật mã (cryptographically secure pseudo-random number generator) trên thiết bị nhúng (ví dụ: dùng bộ sinh số ngẫu nhiên do chip cung cấp).  
  L1: — · L2: ✓ · L3: ✓ · Từ phiên bản: 4.0

- [ ] **C.24** Xác minh rằng firmware có thể tự động cập nhật firmware theo lịch được định trước.  
  L1: — · L2: ✓ · L3: ✓ · Từ phiên bản: 4.0

- [ ] **C.25** Xác minh rằng thiết bị xóa firmware và dữ liệu nhạy cảm khi phát hiện giả mạo hoặc nhận được thông điệp không hợp lệ.  
  L1: — · L2: — · L3: ✓ · Từ phiên bản: 4.0

- [ ] **C.26** Xác minh rằng chỉ sử dụng các vi điều khiển (micro controller) hỗ trợ vô hiệu hóa giao diện gỡ lỗi (ví dụ: JTAG, SWD).  
  L1: — · L2: — · L3: ✓ · Từ phiên bản: 4.0

- [ ] **C.27** Xác minh rằng chỉ sử dụng các vi điều khiển có khả năng bảo vệ đáng kể trước tấn công de-capping và tấn công kênh kề (side channel).  
  L1: — · L2: — · L3: ✓ · Từ phiên bản: 4.0

- [ ] **C.28** Xác minh rằng các đường mạch (trace) nhạy cảm không lộ ra các lớp ngoài của bo mạch in (PCB).  
  L1: — · L2: — · L3: ✓ · Từ phiên bản: 4.0

- [ ] **C.29** Xác minh rằng truyền thông giữa các chip được mã hóa (ví dụ: truyền thông giữa bo mạch chính và bo mạch con).  
  L1: — · L2: — · L3: ✓ · Từ phiên bản: 4.0

- [ ] **C.30** Xác minh rằng thiết bị dùng ký mã (code signing) và kiểm tra mã trước khi thực thi.  
  L1: — · L2: — · L3: ✓ · Từ phiên bản: 4.0

- [ ] **C.31** Xác minh rằng thông tin nhạy cảm giữ trong bộ nhớ được ghi đè bằng số 0 ngay khi không còn cần thiết.  
  L1: — · L2: — · L3: ✓ · Từ phiên bản: 4.0

- [ ] **C.32** Xác minh rằng các ứng dụng firmware sử dụng kernel container để cô lập giữa các ứng dụng.  
  L1: — · L2: — · L3: ✓ · Từ phiên bản: 4.0

- [ ] **C.33** Xác minh rằng các cờ biên dịch an toàn như -fPIE, -fstack-protector-all, -Wl,-z,noexecstack, -Wl,-z,noexecheap được cấu hình cho các bản build firmware.  
  L1: — · L2: — · L3: ✓ · Từ phiên bản: 4.0

- [ ] **C.34** Xác minh rằng các vi điều khiển được cấu hình bảo vệ mã (nếu áp dụng được).  
  L1: — · L2: — · L3: ✓ · Từ phiên bản: 4.0

## Mã đã xóa trong bản gốc (không đánh giá)

1.4.2, 1.4.3, 1.12.1, 4.1.4, 7.3.2, 13.1.2, 13.2.4, 14.3.1
