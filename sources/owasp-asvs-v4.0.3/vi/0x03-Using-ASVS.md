# Sử dụng ASVS (Using the ASVS)

ASVS có hai mục tiêu chính:

* giúp các tổ chức phát triển và duy trì các ứng dụng an toàn.
* cho phép các nhà cung cấp dịch vụ bảo mật, nhà cung cấp công cụ bảo mật và người dùng đồng bộ yêu cầu và sản phẩm của họ.

## Các cấp độ xác minh an toàn ứng dụng (Application Security Verification Levels)

Application Security Verification Standard định nghĩa ba cấp độ xác minh an toàn, mỗi cấp độ tăng dần về mức độ chuyên sâu.

* ASVS Cấp độ 1 dành cho mức bảo đảm thấp, và hoàn toàn có thể kiểm thử xâm nhập được
* ASVS Cấp độ 2 dành cho các ứng dụng chứa dữ liệu nhạy cảm cần được bảo vệ, và là cấp độ được khuyến nghị cho hầu hết các ứng dụng
* ASVS Cấp độ 3 dành cho các ứng dụng quan trọng nhất, tức các ứng dụng thực hiện giao dịch giá trị cao, chứa dữ liệu y tế nhạy cảm, hoặc bất kỳ ứng dụng nào đòi hỏi mức độ tin cậy cao nhất.

Mỗi cấp độ ASVS gồm một danh sách các yêu cầu an toàn. Mỗi yêu cầu này cũng có thể được ánh xạ tới các tính năng và khả năng liên quan đến an toàn mà lập trình viên phải xây dựng vào phần mềm.

![ASVS Levels](https://raw.githubusercontent.com/OWASP/ASVS/master/4.0/images/asvs_40_levels.png "ASVS Levels")

Hình 1 - Các cấp độ của OWASP Application Security Verification Standard 4.0

Cấp độ 1 là cấp độ duy nhất hoàn toàn có thể kiểm thử xâm nhập bằng con người. Các cấp độ còn lại đều đòi hỏi truy cập tài liệu, mã nguồn, cấu hình và những người tham gia quá trình phát triển. Tuy nhiên, dù L1 cho phép kiểm thử "hộp đen" (không có tài liệu và không có mã nguồn), đây không phải là hoạt động bảo đảm hiệu quả và cần chủ động không khuyến khích. Kẻ tấn công độc hại có rất nhiều thời gian, trong khi hầu hết các cuộc kiểm thử xâm nhập kết thúc trong vài tuần. Bên phòng thủ phải xây dựng các biện pháp kiểm soát an toàn, bảo vệ, tìm và khắc phục mọi điểm yếu, cũng như phát hiện và ứng phó với các tác nhân độc hại trong một khoảng thời gian hợp lý. Tác nhân độc hại về cơ bản có thời gian vô hạn và chỉ cần một lớp phòng thủ có kẽ hở, một điểm yếu, hoặc một chỗ thiếu khả năng phát hiện là thành công. Kiểm thử hộp đen, thường được thực hiện vào cuối quá trình phát triển, làm vội, hoặc không làm, hoàn toàn không thể đối phó với sự bất cân xứng đó.

Trong hơn 30 năm qua, kiểm thử hộp đen đã nhiều lần chứng tỏ là bỏ sót các vấn đề an toàn nghiêm trọng, dẫn trực tiếp đến những vụ xâm phạm ngày càng lớn. Chúng tôi đặc biệt khuyến khích sử dụng nhiều hình thức bảo đảm và xác minh an toàn đa dạng, bao gồm việc thay thế kiểm thử xâm nhập bằng kiểm thử xâm nhập dẫn dắt bởi mã nguồn (hybrid) ở Cấp độ 1, với quyền truy cập đầy đủ vào lập trình viên và tài liệu trong suốt quá trình phát triển. Các cơ quan quản lý tài chính không chấp nhận kiểm toán tài chính độc lập mà không được xem sổ sách, giao dịch mẫu, hoặc những người thực hiện các biện pháp kiểm soát. Ngành công nghiệp và chính phủ phải đòi hỏi cùng mức độ minh bạch đó trong lĩnh vực kỹ nghệ phần mềm.

Chúng tôi đặc biệt khuyến khích sử dụng các công cụ bảo mật ngay trong quá trình phát triển. Các công cụ DAST và SAST có thể được pipeline build chạy liên tục để tìm những vấn đề an toàn dễ phát hiện, vốn không bao giờ nên xuất hiện.

Các công cụ tự động và quét trực tuyến không thể hoàn thành hơn một nửa ASVS nếu thiếu sự hỗ trợ của con người. Nếu cần tự động hóa kiểm thử toàn diện cho mỗi bản build, thì dùng kết hợp các unit test và integration test tùy chỉnh cùng các lần quét trực tuyến do build kích hoạt. Lỗi logic nghiệp vụ và kiểm thử kiểm soát truy cập chỉ có thể thực hiện với sự hỗ trợ của con người. Những kiểm thử này nên được chuyển thành unit test và integration test.

## Cách sử dụng tiêu chuẩn này

Một trong những cách tốt nhất để sử dụng Application Security Verification Standard là dùng nó làm bản thiết kế để tạo Danh mục kiểm tra lập trình an toàn (Secure Coding Checklist) dành riêng cho ứng dụng, nền tảng hoặc tổ chức của bạn. Việc điều chỉnh ASVS cho phù hợp với các trường hợp sử dụng của bạn sẽ tăng mức tập trung vào các yêu cầu an toàn quan trọng nhất đối với dự án và môi trường của bạn.

### Cấp độ 1 - Những bước đầu tiên, tự động, hoặc cái nhìn toàn danh mục

Một ứng dụng đạt ASVS Cấp độ 1 nếu nó phòng thủ đầy đủ trước các lỗ hổng an toàn ứng dụng dễ phát hiện và nằm trong OWASP Top 10 cũng như các danh mục kiểm tra tương tự.

Cấp độ 1 là mức tối thiểu mà mọi ứng dụng nên hướng tới. Nó cũng hữu ích như bước đầu tiên trong nỗ lực nhiều giai đoạn, hoặc khi ứng dụng không lưu trữ hay xử lý dữ liệu nhạy cảm nên không cần các biện pháp kiểm soát nghiêm ngặt hơn của Cấp độ 2 hoặc 3. Các biện pháp kiểm soát Cấp độ 1 có thể được kiểm tra tự động bằng công cụ hoặc đơn giản là thủ công mà không cần truy cập mã nguồn. Chúng tôi coi Cấp độ 1 là mức tối thiểu bắt buộc đối với mọi ứng dụng.

Các mối đe dọa đối với ứng dụng nhiều khả năng đến từ những kẻ tấn công dùng kỹ thuật đơn giản, ít công sức để tìm các lỗ hổng dễ phát hiện và dễ khai thác. Điều này trái với kẻ tấn công quyết tâm, sẽ dồn sức tập trung nhắm riêng vào ứng dụng. Nếu dữ liệu mà ứng dụng của bạn xử lý có giá trị cao, bạn hiếm khi nên dừng lại ở một lần rà soát Cấp độ 1.

### Cấp độ 2 - Hầu hết các ứng dụng

Một ứng dụng đạt ASVS Cấp độ 2 (hay Tiêu chuẩn) nếu nó phòng thủ đầy đủ trước hầu hết các rủi ro liên quan đến phần mềm hiện nay.

Cấp độ 2 bảo đảm các biện pháp kiểm soát an toàn được triển khai, hiệu quả và được sử dụng trong ứng dụng. Cấp độ 2 thường phù hợp với các ứng dụng xử lý nhiều giao dịch giữa doanh nghiệp với doanh nghiệp (B2B), bao gồm những ứng dụng xử lý thông tin y tế, triển khai các chức năng quan trọng hoặc nhạy cảm đối với doanh nghiệp, hoặc xử lý các tài sản nhạy cảm khác, hay các ngành mà tính toàn vẹn là khía cạnh then chốt cần bảo vệ cho hoạt động kinh doanh, chẳng hạn ngành game cần ngăn chặn kẻ gian lận và các thủ thuật hack game.

Các mối đe dọa đối với ứng dụng Cấp độ 2 thường là những kẻ tấn công có kỹ năng và động cơ, nhắm vào các mục tiêu cụ thể, dùng các công cụ và kỹ thuật được luyện tập thuần thục và hiệu quả trong việc phát hiện và khai thác điểm yếu của ứng dụng.

### Cấp độ 3 - Giá trị cao, bảo đảm cao, hoặc an toàn cao

ASVS Cấp độ 3 là cấp độ xác minh cao nhất trong ASVS. Cấp độ này thường dành cho các ứng dụng cần mức xác minh an toàn đáng kể, chẳng hạn những ứng dụng có thể thấy trong các lĩnh vực quân sự, y tế và an toàn, hạ tầng trọng yếu, v.v.

Các tổ chức có thể yêu cầu ASVS Cấp độ 3 đối với các ứng dụng thực hiện chức năng quan trọng, nơi sự cố có thể ảnh hưởng đáng kể đến hoạt động của tổ chức, thậm chí đến khả năng tồn tại của tổ chức. Hướng dẫn mẫu về việc áp dụng ASVS Cấp độ 3 được nêu bên dưới. Một ứng dụng đạt ASVS Cấp độ 3 (hay Nâng cao) nếu nó phòng thủ đầy đủ trước các lỗ hổng an toàn ứng dụng nâng cao và đồng thời thể hiện các nguyên tắc thiết kế an toàn tốt.

Ứng dụng ở ASVS Cấp độ 3 đòi hỏi phân tích kiến trúc, lập trình và kiểm thử chuyên sâu hơn so với mọi cấp độ khác. Một ứng dụng an toàn được mô-đun hóa một cách có ý nghĩa (để tạo thuận lợi cho khả năng chống chịu, khả năng mở rộng và trên hết là các lớp bảo mật), và mỗi mô-đun (được tách biệt bởi kết nối mạng và/hoặc thực thể vật lý) tự đảm nhiệm trách nhiệm bảo mật của mình (phòng thủ theo chiều sâu), và các trách nhiệm này cần được tài liệu hóa đúng cách. Các trách nhiệm gồm biện pháp kiểm soát nhằm bảo đảm tính bảo mật (ví dụ: mã hóa), tính toàn vẹn (ví dụ: giao dịch, kiểm tra đầu vào), tính sẵn sàng (ví dụ: xử lý tải một cách êm thấm), xác thực (kể cả giữa các hệ thống), phân quyền, và kiểm toán (ghi log).

## Áp dụng ASVS trong thực tế

Các mối đe dọa khác nhau có động cơ khác nhau. Một số ngành có tài sản thông tin và công nghệ đặc thù cùng các yêu cầu tuân thủ quy định riêng theo lĩnh vực.

Các tổ chức được khuyến khích mạnh mẽ xem xét sâu các đặc điểm rủi ro riêng của mình dựa trên bản chất hoạt động kinh doanh, và dựa trên rủi ro đó cùng các yêu cầu kinh doanh để xác định cấp độ ASVS phù hợp.

## Cách tham chiếu các yêu cầu ASVS

Mỗi yêu cầu có một mã định danh theo định dạng `<chapter>.<section>.<requirement>` (`<chương>.<mục>.<yêu cầu>`) trong đó mỗi thành phần là một số, ví dụ: `1.11.3`.
- Giá trị `<chapter>` tương ứng với chương chứa yêu cầu, ví dụ: tất cả các yêu cầu `1.#.#` thuộc chương `Architecture`.
- Giá trị `<section>` tương ứng với mục trong chương nơi yêu cầu xuất hiện, ví dụ: tất cả các yêu cầu `1.11.#` nằm trong mục `Business Logic Architecture` của chương `Architecture`.
- Giá trị `<requirement>` xác định yêu cầu cụ thể trong chương và mục, ví dụ: `1.11.3`, mà tính đến phiên bản 4.0.3 của tiêu chuẩn này là:

> Verify that all high-value business logic flows, including authentication, session management and access control are thread safe and resistant to time-of-check and time-of-use race conditions.
>
> (Bản dịch: Xác minh rằng mọi luồng logic nghiệp vụ giá trị cao, bao gồm xác thực, quản lý phiên và kiểm soát truy cập, đều an toàn luồng (thread safe) và chống được các điều kiện tranh chấp time-of-check và time-of-use.)

Các mã định danh có thể thay đổi giữa các phiên bản của tiêu chuẩn, do đó nên để các tài liệu, báo cáo hoặc công cụ khác dùng định dạng: `v<version>-<chapter>.<section>.<requirement>`, trong đó 'version' là thẻ phiên bản ASVS. Ví dụ: `v4.0.3-1.11.3` sẽ được hiểu cụ thể là yêu cầu thứ 3 trong mục 'Business Logic Architecture' của chương 'Architecture' từ phiên bản 4.0.3. (Có thể tóm tắt là `v<version>-<requirement_identifier>`.)

Lưu ý: Chữ `v` đứng trước phần phiên bản phải viết thường.

Nếu các mã định danh được dùng mà không kèm phần `v<version>` thì mặc nhiên hiểu là tham chiếu đến nội dung mới nhất của Application Security Verification Standard. Hiển nhiên khi tiêu chuẩn phát triển và thay đổi, điều này trở nên có vấn đề, và đó là lý do người viết tài liệu hoặc lập trình viên nên bao gồm phần phiên bản.

Danh sách yêu cầu ASVS được cung cấp ở các định dạng CSV, JSON và các định dạng khác có thể hữu ích cho việc tham chiếu hoặc sử dụng bằng chương trình.
