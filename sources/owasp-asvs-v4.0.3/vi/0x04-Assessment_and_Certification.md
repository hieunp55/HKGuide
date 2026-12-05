# Đánh giá và Chứng nhận (Assessment and Certification)

## Lập trường của OWASP về chứng nhận ASVS và dấu hiệu tin cậy (Trust Marks)

OWASP, là tổ chức phi lợi nhuận phi thương mại không thiên vị nhà cung cấp, hiện không chứng nhận bất kỳ nhà cung cấp, đơn vị xác minh hay phần mềm nào.

Mọi tuyên bố bảo đảm, dấu hiệu tin cậy hoặc chứng nhận như vậy đều không được OWASP chính thức thẩm định, đăng ký hay chứng nhận, vì vậy tổ chức dựa vào một nhận định như thế cần thận trọng với mức độ tin cậy dành cho bất kỳ bên thứ ba hay dấu hiệu tin cậy nào tuyên bố có chứng nhận ASVS.

Điều này không nên ngăn cản các tổ chức cung cấp dịch vụ bảo đảm như vậy, miễn là họ không tuyên bố có chứng nhận chính thức của OWASP.

## Hướng dẫn dành cho các tổ chức chứng nhận (Guidance for Certifying Organizations)

Application Security Verification Standard có thể được dùng để xác minh ứng dụng theo hình thức "sách mở" (open book), bao gồm quyền truy cập mở và không hạn chế vào các nguồn lực chính như kiến trúc sư và lập trình viên, tài liệu dự án, mã nguồn, quyền truy cập đã xác thực vào hệ thống kiểm thử (gồm truy cập một hoặc nhiều tài khoản cho mỗi vai trò), đặc biệt đối với các xác minh L2 và L3.

Trước đây, kiểm thử xâm nhập và rà soát mã nguồn an toàn thường chỉ nêu các vấn đề "theo ngoại lệ", tức là chỉ các phép kiểm thử thất bại mới xuất hiện trong báo cáo cuối cùng. Một tổ chức chứng nhận phải đưa vào mọi báo cáo phạm vi xác minh (đặc biệt nếu một thành phần chính nằm ngoài phạm vi, chẳng hạn xác thực SSO), bản tóm tắt các phát hiện xác minh, bao gồm cả các phép kiểm thử đạt và không đạt, kèm chỉ dẫn rõ ràng về cách khắc phục các phép kiểm thử không đạt.

Một số yêu cầu xác minh có thể không áp dụng cho ứng dụng được kiểm thử. Ví dụ, nếu bạn cung cấp cho khách hàng một API tầng dịch vụ không lưu trạng thái (stateless) mà không có phần triển khai phía client, thì nhiều yêu cầu trong V3 Session Management không áp dụng trực tiếp. Trong trường hợp đó, tổ chức chứng nhận vẫn có thể tuyên bố tuân thủ ASVS đầy đủ, nhưng phải nêu rõ trong mọi báo cáo lý do không áp dụng của các yêu cầu xác minh bị loại trừ đó.

Lưu giữ hồ sơ làm việc chi tiết, ảnh chụp màn hình hoặc video, các script để khai thác một vấn đề một cách ổn định và lặp lại được, cùng các bản ghi điện tử của quá trình kiểm thử, chẳng hạn log của proxy chặn bắt (intercepting proxy) và các ghi chú liên quan như danh sách dọn dẹp, được coi là thực hành tiêu chuẩn của ngành và có thể thật sự hữu ích làm bằng chứng cho các phát hiện đối với những lập trình viên hoài nghi nhất. Chỉ chạy một công cụ và báo cáo các lỗi là không đủ; việc này hoàn toàn không cung cấp đủ bằng chứng rằng mọi vấn đề ở cấp độ chứng nhận đã được kiểm thử, và kiểm thử kỹ lưỡng. Trong trường hợp có tranh chấp, phải có đủ bằng chứng bảo đảm để chứng minh từng yêu cầu được xác minh đều đã thực sự được kiểm thử.

### Phương pháp kiểm thử (Testing Method)

Các tổ chức chứng nhận được tự do lựa chọn phương pháp kiểm thử phù hợp, nhưng nên nêu rõ chúng trong báo cáo.

Tùy vào ứng dụng được kiểm thử và yêu cầu xác minh, có thể dùng các phương pháp kiểm thử khác nhau để đạt mức tin cậy tương đương về kết quả. Ví dụ, việc xác nhận hiệu quả của các cơ chế kiểm tra đầu vào của ứng dụng có thể được phân tích bằng kiểm thử xâm nhập thủ công hoặc bằng phân tích mã nguồn.

#### Vai trò của các công cụ kiểm thử bảo mật tự động

Việc sử dụng các công cụ kiểm thử xâm nhập tự động được khuyến khích để đạt độ bao phủ lớn nhất có thể.

Không thể hoàn thành đầy đủ việc xác minh ASVS chỉ bằng các công cụ kiểm thử xâm nhập tự động. Mặc dù phần lớn các yêu cầu ở L1 có thể thực hiện bằng kiểm thử tự động, nhưng đa số các yêu cầu nói chung không phù hợp với kiểm thử xâm nhập tự động.

Xin lưu ý rằng ranh giới giữa kiểm thử tự động và thủ công đã mờ dần khi ngành an toàn ứng dụng trưởng thành. Các công cụ tự động thường được chuyên gia tinh chỉnh thủ công, và những người kiểm thử thủ công thường tận dụng nhiều loại công cụ tự động.

#### Vai trò của kiểm thử xâm nhập (Penetration Testing)

Ở phiên bản 4.0, chúng tôi quyết định làm cho L1 hoàn toàn có thể kiểm thử xâm nhập mà không cần truy cập mã nguồn, tài liệu hay lập trình viên. Hai hạng mục về ghi log, vốn cần thiết để tuân thủ OWASP Top 10 2017 A10, sẽ cần phỏng vấn, ảnh chụp màn hình hoặc thu thập bằng chứng khác, giống như trong OWASP Top 10 2017. Tuy nhiên, kiểm thử mà không có quyền truy cập thông tin cần thiết không phải là phương pháp xác minh an toàn lý tưởng, vì nó bỏ lỡ khả năng rà soát mã nguồn, xác định các mối đe dọa và biện pháp kiểm soát còn thiếu, cũng như thực hiện kiểm thử kỹ lưỡng hơn nhiều trong khung thời gian ngắn hơn.

Khi có thể, cần có quyền truy cập vào lập trình viên, tài liệu, mã nguồn, và một ứng dụng kiểm thử với dữ liệu không phải dữ liệu sản xuất khi thực hiện đánh giá L2 hoặc L3. Kiểm thử xâm nhập ở các cấp độ này đòi hỏi mức độ truy cập như vậy, mà chúng tôi gọi là "hybrid reviews" (rà soát kết hợp) hoặc "hybrid penetration tests" (kiểm thử xâm nhập kết hợp).

## Các cách sử dụng khác của ASVS (Other uses for the ASVS)

Ngoài việc dùng để đánh giá an toàn của một ứng dụng, chúng tôi đã xác định một số cách sử dụng tiềm năng khác của ASVS.

### Làm hướng dẫn chi tiết về kiến trúc an toàn

Một trong những cách dùng phổ biến nhất của Application Security Verification Standard là làm nguồn tham khảo cho các kiến trúc sư bảo mật. Sherwood Applied Business Security Architecture (SABSA) thiếu nhiều thông tin cần thiết để hoàn thành một cuộc rà soát kiến trúc an toàn ứng dụng kỹ lưỡng. ASVS có thể được dùng để lấp các khoảng trống đó bằng cách cho phép các kiến trúc sư bảo mật chọn biện pháp kiểm soát tốt hơn cho các vấn đề thường gặp, chẳng hạn các mẫu bảo vệ dữ liệu và chiến lược kiểm tra đầu vào.

### Làm vật thay thế cho các danh mục kiểm tra lập trình an toàn có sẵn

Nhiều tổ chức có thể hưởng lợi từ việc áp dụng ASVS, bằng cách chọn một trong ba cấp độ, hoặc bằng cách tạo bản fork ASVS và thay đổi yêu cầu đối với từng mức rủi ro ứng dụng theo cách đặc thù cho lĩnh vực của mình. Chúng tôi khuyến khích kiểu fork này miễn là giữ được khả năng truy vết, sao cho nếu một ứng dụng đã đạt yêu cầu 4.1, thì điều đó có cùng ý nghĩa đối với các bản fork như đối với tiêu chuẩn khi nó tiến hóa.

### Làm kim chỉ nam cho unit test và integration test tự động

ASVS được thiết kế để có tính kiểm thử cao, ngoại trừ duy nhất các yêu cầu về kiến trúc và mã độc. Bằng cách xây dựng unit test và integration test kiểm tra các trường hợp fuzz và lạm dụng cụ thể và liên quan, ứng dụng gần như tự xác minh được ở mỗi lần build. Ví dụ, có thể viết thêm các test cho bộ test của một controller đăng nhập, kiểm tra tham số username với các username mặc định phổ biến, liệt kê tài khoản (account enumeration), brute force, LDAP injection, SQL injection và XSS. Tương tự, test trên tham số password nên bao gồm các mật khẩu phổ biến, độ dài mật khẩu, null byte injection, bỏ tham số, XSS, và nhiều thứ khác.

### Cho đào tạo phát triển an toàn

ASVS cũng có thể được dùng để xác định các đặc trưng của phần mềm an toàn. Nhiều khóa học "lập trình an toàn" thực chất chỉ là khóa học hacking đạo đức kèm một ít mẹo lập trình. Điều đó chưa chắc giúp lập trình viên viết mã an toàn hơn. Thay vào đó, các khóa học phát triển an toàn có thể dùng ASVS với trọng tâm là các biện pháp kiểm soát chủ động (proactive controls) có trong ASVS, thay vì danh sách Top 10 những điều tiêu cực không nên làm.

### Làm động lực cho an toàn ứng dụng theo agile

ASVS có thể được dùng trong quy trình phát triển agile như một khuôn khổ để xác định các công việc cụ thể mà nhóm cần thực hiện để có một sản phẩm an toàn. Một cách tiếp cận có thể là: bắt đầu từ Cấp độ 1, xác minh ứng dụng hoặc hệ thống cụ thể theo các yêu cầu ASVS của cấp độ đã chọn, tìm các biện pháp kiểm soát còn thiếu và tạo các ticket/task cụ thể trong backlog. Điều này giúp ưu tiên hóa các công việc cụ thể (hay grooming), và làm cho yếu tố bảo mật hiển thị trong quy trình agile. Cách này cũng có thể dùng để ưu tiên các công việc kiểm toán và rà soát trong tổ chức, trong đó một yêu cầu ASVS cụ thể có thể là động lực cho việc rà soát, tái cấu trúc hoặc kiểm toán đối với một thành viên cụ thể trong nhóm, và hiển thị như "nợ" (debt) trong backlog mà cuối cùng cần được hoàn thành.

### Làm khuôn khổ hướng dẫn việc mua sắm phần mềm an toàn

ASVS là khuôn khổ rất tốt để hỗ trợ việc mua sắm phần mềm an toàn hoặc mua dịch vụ phát triển tùy biến. Bên mua có thể đơn giản đặt yêu cầu rằng phần mềm họ muốn mua phải được phát triển ở ASVS cấp độ X, và yêu cầu bên bán chứng minh rằng phần mềm đáp ứng ASVS cấp độ X. Cách này hoạt động tốt khi kết hợp với OWASP Secure Software Contract Annex
