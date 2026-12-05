# V2 Xác thực

## Mục tiêu kiểm soát

Xác thực là hành động thiết lập, hoặc xác nhận, một ai đó (hoặc một thứ gì đó) là xác thực, và rằng các tuyên bố do một người đưa ra hoặc về một thiết bị là đúng, chống được việc mạo danh, và ngăn việc khôi phục hoặc chặn bắt mật khẩu.

Khi ASVS được phát hành lần đầu, tên người dùng + mật khẩu là hình thức xác thực phổ biến nhất bên ngoài các hệ thống bảo mật cao. Xác thực đa yếu tố (MFA) được chấp nhận rộng rãi trong giới bảo mật nhưng hiếm khi được yêu cầu ở nơi khác. Khi số vụ rò rỉ mật khẩu tăng lên, quan niệm rằng tên người dùng là bí mật và mật khẩu là không ai biết đã khiến nhiều biện pháp kiểm soát bảo mật không còn đứng vững. Ví dụ, NIST 800-63 coi tên người dùng và xác thực dựa trên tri thức (KBA) là thông tin công khai, thông báo qua SMS và email là các [loại bộ xác thực "bị hạn chế"](https://pages.nist.gov/800-63-FAQ/#q-b1), và mật khẩu là đã bị lộ từ trước. Thực tế này khiến các bộ xác thực dựa trên tri thức, khôi phục qua SMS và email, lịch sử mật khẩu, độ phức tạp và xoay vòng mật khẩu trở nên vô dụng. Các biện pháp này vốn luôn kém hữu ích, thường buộc người dùng nghĩ ra mật khẩu yếu mỗi vài tháng, nhưng với hơn 5 tỷ bản ghi tên người dùng và mật khẩu bị rò rỉ, đã đến lúc chuyển sang hướng khác.

Trong tất cả các chương của ASVS, chương xác thực và quản lý phiên đã thay đổi nhiều nhất. Việc áp dụng các thực hành hàng đầu hiệu quả, dựa trên bằng chứng sẽ là thách thức đối với nhiều người, và điều đó hoàn toàn ổn. Chúng ta phải bắt đầu quá trình chuyển đổi sang tương lai hậu mật khẩu ngay từ bây giờ.

## NIST 800-63 - Tiêu chuẩn xác thực hiện đại, dựa trên bằng chứng

[NIST 800-63b](https://pages.nist.gov/800-63-3/sp800-63b.html) là một tiêu chuẩn hiện đại, dựa trên bằng chứng, và đại diện cho lời khuyên tốt nhất hiện có, bất kể khả năng áp dụng. Tiêu chuẩn này hữu ích cho mọi tổ chức trên toàn thế giới nhưng đặc biệt liên quan đến các cơ quan Hoa Kỳ và những đơn vị làm việc với các cơ quan Hoa Kỳ.

Thuật ngữ của NIST 800-63 có thể hơi khó hiểu lúc đầu, đặc biệt nếu bạn chỉ quen với xác thực tên người dùng + mật khẩu. Những tiến bộ trong xác thực hiện đại là cần thiết, nên chúng tôi phải giới thiệu các thuật ngữ sẽ trở nên phổ biến trong tương lai, nhưng chúng tôi hiểu khó khăn trong việc nắm bắt cho đến khi ngành thống nhất các thuật ngữ mới này. Chúng tôi đã cung cấp bảng thuật ngữ ở cuối chương này để hỗ trợ. Chúng tôi đã diễn đạt lại nhiều yêu cầu để đáp ứng ý định của yêu cầu, thay vì câu chữ của yêu cầu. Ví dụ, ASVS dùng thuật ngữ "mật khẩu" (password) trong khi NIST dùng "memorized secret" (bí mật ghi nhớ) xuyên suốt tiêu chuẩn này.

ASVS V2 Xác thực, V3 Quản lý phiên và ở mức độ thấp hơn là V4 Kiểm soát truy cập đã được điều chỉnh để trở thành một tập con tuân thủ của các biện pháp kiểm soát NIST 800-63b được chọn lọc, tập trung vào các mối đe dọa phổ biến và các điểm yếu xác thực thường bị khai thác. Khi cần tuân thủ đầy đủ NIST 800-63, vui lòng tham khảo NIST 800-63.

### Lựa chọn mức NIST AAL phù hợp

Application Security Verification Standard đã cố gắng ánh xạ ASVS L1 với các yêu cầu NIST AAL1, L2 với AAL2 và L3 với AAL3. Tuy nhiên, cách tiếp cận coi ASVS Mức 1 là các biện pháp kiểm soát "thiết yếu" có thể không nhất thiết là mức AAL đúng để xác minh một ứng dụng hoặc API. Ví dụ, nếu ứng dụng là ứng dụng Mức 3 hoặc có yêu cầu quy định phải đạt AAL3, nên chọn Mức 3 trong các chương V2 và V3 Quản lý phiên. Việc lựa chọn Mức khẳng định xác thực (AAL) tuân thủ NIST nên được thực hiện theo hướng dẫn NIST 800-63b như nêu trong *Selecting AAL* tại [NIST 800-63b Section 6.2](https://pages.nist.gov/800-63-3/sp800-63-3.html#AAL_CYOA).

## Chú giải

Ứng dụng luôn có thể vượt quá các yêu cầu của mức hiện tại, đặc biệt nếu xác thực hiện đại nằm trong lộ trình của ứng dụng. Trước đây, ASVS yêu cầu bắt buộc MFA. NIST không yêu cầu bắt buộc MFA. Do đó, chúng tôi dùng ký hiệu tùy chọn trong chương này để chỉ ra nơi ASVS khuyến khích nhưng không yêu cầu một biện pháp kiểm soát. Các ký hiệu sau được dùng xuyên suốt tiêu chuẩn này:

| Ký hiệu | Mô tả |
| :--: | :-- |
| | Không yêu cầu |
| o | Khuyến nghị, nhưng không bắt buộc |
| ✓ | Bắt buộc |

## V2.1 Bảo mật mật khẩu

Mật khẩu, được NIST 800-63 gọi là "Memorized Secrets" (bí mật ghi nhớ), bao gồm mật khẩu, mã PIN, mẫu hình mở khóa, chọn đúng chú mèo con hoặc một thành phần hình ảnh khác, và cụm từ mật khẩu (passphrase). Chúng thường được coi là "thứ bạn biết", và thường được dùng làm bộ xác thực đơn yếu tố. Việc tiếp tục sử dụng xác thực đơn yếu tố gặp những thách thức đáng kể, bao gồm hàng tỷ tên người dùng và mật khẩu hợp lệ bị lộ trên Internet, mật khẩu mặc định hoặc yếu, bảng cầu vồng (rainbow table) và các từ điển có thứ tự của những mật khẩu phổ biến nhất.

Ứng dụng nên khuyến khích mạnh mẽ người dùng đăng ký xác thực đa yếu tố, và nên cho phép người dùng tái sử dụng các token họ đã sở hữu, chẳng hạn token FIDO hoặc U2F, hoặc liên kết đến một nhà cung cấp dịch vụ thông tin xác thực cung cấp xác thực đa yếu tố.

Các nhà cung cấp dịch vụ thông tin xác thực (CSP) cung cấp danh tính liên kết cho người dùng. Người dùng thường có nhiều hơn một danh tính với nhiều CSP, chẳng hạn danh tính doanh nghiệp dùng Azure AD, Okta, Ping Identity hoặc Google, hoặc danh tính người tiêu dùng dùng Facebook, Twitter, Google hoặc WeChat, chỉ để nêu một vài lựa chọn phổ biến. Danh sách này không phải là sự chứng thực cho các công ty hay dịch vụ đó, mà chỉ khuyến khích lập trình viên cân nhắc thực tế rằng nhiều người dùng có nhiều danh tính đã được thiết lập. Các tổ chức nên cân nhắc tích hợp với danh tính người dùng hiện có, tùy theo hồ sơ rủi ro về mức độ mạnh của việc chứng minh danh tính của CSP. Ví dụ, khó có khả năng một cơ quan chính phủ chấp nhận danh tính mạng xã hội làm thông tin đăng nhập cho các hệ thống nhạy cảm, vì dễ tạo danh tính giả hoặc dùng một lần, trong khi một công ty trò chơi di động có thể cần tích hợp với các nền tảng mạng xã hội lớn để mở rộng lượng người chơi hoạt động.

| # | Mô tả | L1 | L2 | L3 | CWE | [NIST &sect;](https://pages.nist.gov/800-63-3/sp800-63b.html) |
| :---: | :--- | :---: | :---:| :---: | :---: | :---: |
| **2.1.1** | Xác minh rằng mật khẩu do người dùng đặt có độ dài tối thiểu 12 ký tự (sau khi gộp nhiều khoảng trắng liên tiếp). ([C6](https://owasp.org/www-project-proactive-controls/#div-numbering)) | ✓ | ✓ | ✓ | 521 | 5.1.1.2 |
| **2.1.2** | Xác minh rằng mật khẩu có độ dài tối thiểu 64 ký tự được cho phép, và mật khẩu dài hơn 128 ký tự bị từ chối. ([C6](https://owasp.org/www-project-proactive-controls/#div-numbering)) | ✓ | ✓ | ✓ | 521 | 5.1.1.2 |
| **2.1.3** | Xác minh rằng không thực hiện cắt bớt mật khẩu. Tuy nhiên, nhiều khoảng trắng liên tiếp có thể được thay bằng một khoảng trắng duy nhất. ([C6](https://owasp.org/www-project-proactive-controls/#div-numbering)) | ✓ | ✓ | ✓ | 521 | 5.1.1.2 |
| **2.1.4** | Xác minh rằng mọi ký tự Unicode có thể in được, bao gồm các ký tự trung lập về ngôn ngữ như khoảng trắng và Emoji, đều được phép dùng trong mật khẩu. | ✓ | ✓ | ✓ | 521 | 5.1.1.2 |
| **2.1.5** | Xác minh người dùng có thể đổi mật khẩu của mình. | ✓ | ✓ | ✓ | 620 | 5.1.1.2 |
| **2.1.6** | Xác minh rằng chức năng đổi mật khẩu yêu cầu mật khẩu hiện tại và mật khẩu mới của người dùng. | ✓ | ✓ | ✓ | 620 | 5.1.1.2 |
| **2.1.7** | Xác minh rằng mật khẩu được gửi trong quá trình đăng ký tài khoản, đăng nhập và đổi mật khẩu được kiểm tra đối chiếu với một tập các mật khẩu đã bị lộ, hoặc cục bộ (chẳng hạn 1.000 hoặc 10.000 mật khẩu phổ biến nhất phù hợp với chính sách mật khẩu của hệ thống) hoặc dùng một API bên ngoài. Nếu dùng API, nên dùng bằng chứng không tri thức (zero knowledge proof) hoặc cơ chế khác để bảo đảm mật khẩu dạng văn bản thuần không được gửi đi hoặc không được dùng khi xác minh tình trạng bị lộ của mật khẩu. Nếu mật khẩu đã bị lộ, ứng dụng phải yêu cầu người dùng đặt mật khẩu mới chưa bị lộ. ([C6](https://owasp.org/www-project-proactive-controls/#div-numbering)) | ✓ | ✓ | ✓ | 521 | 5.1.1.2 |
| **2.1.8** | Xác minh rằng có cung cấp thanh đo độ mạnh mật khẩu để giúp người dùng đặt mật khẩu mạnh hơn. | ✓ | ✓ | ✓ | 521 | 5.1.1.2 |
| **2.1.9** | Xác minh rằng không có quy tắc cấu thành mật khẩu hạn chế loại ký tự được phép. Không được yêu cầu chữ hoa hoặc chữ thường hoặc chữ số hoặc ký tự đặc biệt. ([C6](https://owasp.org/www-project-proactive-controls/#div-numbering)) | ✓ | ✓ | ✓ | 521 | 5.1.1.2 |
| **2.1.10** | Xác minh rằng không có yêu cầu xoay vòng thông tin xác thực định kỳ hoặc lịch sử mật khẩu. | ✓ | ✓ | ✓ | 263 | 5.1.1.2 |
| **2.1.11** | Xác minh rằng chức năng "dán" (paste), trình hỗ trợ mật khẩu của trình duyệt và các trình quản lý mật khẩu bên ngoài được cho phép. | ✓ | ✓ | ✓ | 521 | 5.1.1.2 |
| **2.1.12** | Xác minh rằng người dùng có thể chọn tạm thời xem toàn bộ mật khẩu đang bị che, hoặc tạm thời xem ký tự cuối cùng vừa nhập của mật khẩu trên các nền tảng không có sẵn chức năng này. | ✓ | ✓ | ✓ | 521 | 5.1.1.2 |

Lưu ý: Mục tiêu của việc cho phép người dùng xem mật khẩu hoặc xem tạm thời ký tự cuối là cải thiện khả năng sử dụng khi nhập thông tin xác thực, đặc biệt với mật khẩu dài hơn, cụm từ mật khẩu và trình quản lý mật khẩu. Một lý do khác để đưa vào yêu cầu này là ngăn chặn hoặc tránh việc các báo cáo kiểm thử yêu cầu không cần thiết các tổ chức phải ghi đè hành vi trường mật khẩu tích hợp sẵn của nền tảng để loại bỏ trải nghiệm bảo mật thân thiện với người dùng hiện đại này.

## V2.2 Bảo mật bộ xác thực chung

Tính linh hoạt của bộ xác thực là yếu tố thiết yếu để ứng dụng đáp ứng được tương lai. Hãy tái cấu trúc các bộ xác minh của ứng dụng để cho phép thêm các bộ xác thực theo ưu tiên của người dùng, đồng thời cho phép loại bỏ các bộ xác thực lỗi thời hoặc không an toàn một cách có trật tự.

NIST coi email và SMS là các [loại bộ xác thực "bị hạn chế"](https://pages.nist.gov/800-63-FAQ/#q-b1), và chúng có khả năng bị loại khỏi NIST 800-63 và do đó cả ASVS vào một thời điểm nào đó trong tương lai. Ứng dụng nên lên kế hoạch lộ trình không đòi hỏi sử dụng email hoặc SMS.

| # | Mô tả | L1 | L2 | L3 | CWE | [NIST &sect;](https://pages.nist.gov/800-63-3/sp800-63b.html) |
| :---: | :--- | :---: | :---:| :---: | :---: | :---: |
| **2.2.1** | Xác minh rằng các biện pháp kiểm soát chống tự động hóa có hiệu quả trong việc giảm thiểu kiểm thử thông tin xác thực bị lộ, tấn công vét cạn (brute force) và tấn công khóa tài khoản. Các biện pháp này bao gồm chặn các mật khẩu bị lộ phổ biến nhất, khóa mềm, giới hạn tốc độ, CAPTCHA, độ trễ tăng dần giữa các lần thử, hạn chế địa chỉ IP, hoặc các hạn chế dựa trên rủi ro như vị trí, lần đăng nhập đầu tiên trên một thiết bị, các lần thử mở khóa tài khoản gần đây, hoặc tương tự. Xác minh rằng không thể có quá 100 lần thử thất bại mỗi giờ trên một tài khoản. | ✓ | ✓ | ✓ | 307 | 5.2.2 / 5.1.1.2 / 5.1.4.2 / 5.1.5.2 |
| **2.2.2** | Xác minh rằng việc dùng các bộ xác thực yếu (như SMS và email) bị giới hạn ở xác minh thứ cấp và phê duyệt giao dịch, và không thay thế cho các phương thức xác thực an toàn hơn. Xác minh rằng các phương thức mạnh hơn được đưa ra trước các phương thức yếu, người dùng nhận thức được các rủi ro, hoặc có các biện pháp phù hợp để hạn chế rủi ro bị xâm phạm tài khoản. | ✓ | ✓ | ✓ | 304 | 5.2.10 |
| **2.2.3** | Xác minh rằng các thông báo an toàn được gửi đến người dùng sau khi cập nhật thông tin xác thực, chẳng hạn đặt lại thông tin xác thực, thay đổi email hoặc địa chỉ, đăng nhập từ các vị trí lạ hoặc rủi ro. Nên dùng thông báo đẩy (push) - thay vì SMS hoặc email - nhưng nếu không có thông báo đẩy, SMS hoặc email vẫn chấp nhận được miễn là không tiết lộ thông tin nhạy cảm trong thông báo. | ✓ | ✓ | ✓ | 620 | |
| **2.2.4** | Xác minh khả năng chống mạo danh trước tấn công lừa đảo (phishing), chẳng hạn dùng xác thực đa yếu tố, thiết bị mật mã có chủ đích (như khóa kết nối có thao tác nhấn để xác thực), hoặc ở các mức AAL cao hơn, chứng chỉ phía client. | | | ✓ | 308 | 5.2.5 |
| **2.2.5** | Xác minh rằng khi Nhà cung cấp dịch vụ thông tin xác thực (CSP) và ứng dụng xác minh xác thực được tách riêng, TLS xác thực lẫn nhau (mutually authenticated TLS) được thiết lập giữa hai điểm cuối. | | | ✓ | 319 | 5.2.6 |
| **2.2.6** | Xác minh khả năng chống phát lại (replay) thông qua việc bắt buộc sử dụng thiết bị Mật khẩu dùng một lần (OTP), bộ xác thực mật mã hoặc mã tra cứu. | | | ✓ | 308 | 5.2.8 |
| **2.2.7** | Xác minh ý định xác thực bằng cách yêu cầu nhập token OTP hoặc một hành động do người dùng khởi tạo, chẳng hạn nhấn nút trên khóa phần cứng FIDO. | | | ✓ | 308 | 5.2.9 |

## V2.3 Vòng đời bộ xác thực

Bộ xác thực là mật khẩu, token mềm, token phần cứng và thiết bị sinh trắc học. Vòng đời của bộ xác thực rất quan trọng đối với bảo mật của ứng dụng - nếu bất kỳ ai cũng có thể tự đăng ký tài khoản mà không có bằng chứng danh tính, thì khó có thể tin tưởng vào việc khẳng định danh tính. Với các trang mạng xã hội như Reddit, điều đó hoàn toàn ổn. Với các hệ thống ngân hàng, việc tập trung nhiều hơn vào đăng ký và cấp phát thông tin xác thực và thiết bị là then chốt đối với bảo mật của ứng dụng.

Lưu ý: Mật khẩu không được có thời hạn sử dụng tối đa hoặc phải xoay vòng mật khẩu. Mật khẩu nên được kiểm tra xem có bị lộ hay không, không phải thay thế định kỳ.

| # | Mô tả | L1 | L2 | L3 | CWE | [NIST &sect;](https://pages.nist.gov/800-63-3/sp800-63b.html) |
| :---: | :--- | :---: | :---:| :---: | :---: | :---: |
| **2.3.1** | Xác minh rằng mật khẩu ban đầu hoặc mã kích hoạt do hệ thống tạo ra NÊN được sinh ngẫu nhiên một cách an toàn, NÊN dài ít nhất 6 ký tự, CÓ THỂ chứa chữ cái và chữ số, và hết hạn sau một khoảng thời gian ngắn. Các bí mật ban đầu này không được phép trở thành mật khẩu dài hạn. | ✓ | ✓ | ✓ | 330 | 5.1.1.2 / A.3 |
| **2.3.2** | Xác minh rằng việc đăng ký và sử dụng các thiết bị xác thực do người dùng cung cấp được hỗ trợ, chẳng hạn token U2F hoặc FIDO. | | ✓ | ✓ | 308 | 6.1.3 |
| **2.3.3** | Xác minh rằng hướng dẫn gia hạn được gửi với đủ thời gian để gia hạn các bộ xác thực có giới hạn thời gian. | | ✓ | ✓ | 287 | 6.1.4 |

## V2.4 Lưu trữ thông tin xác thực

Kiến trúc sư và lập trình viên nên tuân thủ phần này khi xây dựng hoặc tái cấu trúc mã. Phần này chỉ có thể được xác minh đầy đủ bằng đánh giá mã nguồn hoặc thông qua các bài kiểm thử đơn vị hoặc tích hợp an toàn. Kiểm thử xâm nhập không thể xác định bất kỳ vấn đề nào trong số này.

Danh sách các hàm dẫn xuất khóa một chiều được phê duyệt được nêu chi tiết trong NIST 800-63 B mục 5.1.1.2, và trong [BSI Kryptographische Verfahren: Empfehlungen und Schlussell&auml;ngen (2018)](https://www.bsi.bund.de/SharedDocs/Downloads/DE/BSI/Publikationen/TechnischeRichtlinien/TR02102/BSI-TR-02102.pdf?__blob=publicationFile). Có thể chọn các tiêu chuẩn thuật toán và độ dài khóa mới nhất của quốc gia hoặc khu vực thay cho các lựa chọn này.

Phần này không thể kiểm thử xâm nhập, nên các biện pháp kiểm soát không được đánh dấu L1. Tuy nhiên, phần này có tầm quan trọng sống còn đối với bảo mật thông tin xác thực nếu chúng bị đánh cắp, vì vậy nếu rẽ nhánh (fork) ASVS để làm hướng dẫn kiến trúc, hướng dẫn lập trình hoặc danh sách kiểm tra đánh giá mã nguồn, hãy đặt lại các biện pháp kiểm soát này về L1 trong phiên bản riêng của bạn.

| # | Mô tả | L1 | L2 | L3 | CWE | [NIST &sect;](https://pages.nist.gov/800-63-3/sp800-63b.html) |
| :---: | :--- | :---: | :---:| :---: | :---: | :---: |
| **2.4.1** | Xác minh rằng mật khẩu được lưu trữ ở dạng chống được các cuộc tấn công ngoại tuyến. Mật khẩu PHẢI được thêm salt và băm bằng hàm dẫn xuất khóa một chiều hoặc hàm băm mật khẩu được phê duyệt. Các hàm dẫn xuất khóa và băm mật khẩu nhận đầu vào là mật khẩu, salt và hệ số chi phí khi tạo giá trị băm mật khẩu. ([C6](https://owasp.org/www-project-proactive-controls/#div-numbering)) | | ✓ | ✓ | 916 | 5.1.1.2 |
| **2.4.2** | Xác minh rằng salt có độ dài ít nhất 32 bit và được chọn tùy ý để giảm thiểu va chạm giá trị salt giữa các giá trị băm được lưu trữ. Với mỗi thông tin xác thực, một giá trị salt duy nhất và giá trị băm kết quả PHẢI được lưu trữ. ([C6](https://owasp.org/www-project-proactive-controls/#div-numbering)) | | ✓ | ✓ | 916 | 5.1.1.2 |
| **2.4.3** | Xác minh rằng nếu dùng PBKDF2, số vòng lặp NÊN lớn nhất mà hiệu năng máy chủ xác minh cho phép, thường là ít nhất 100.000 vòng lặp. ([C6](https://owasp.org/www-project-proactive-controls/#div-numbering)) | | ✓ | ✓ | 916 | 5.1.1.2 |
| **2.4.4** | Xác minh rằng nếu dùng bcrypt, hệ số công việc (work factor) NÊN lớn nhất mà hiệu năng máy chủ xác minh cho phép, với mức tối thiểu là 10. ([C6](https://owasp.org/www-project-proactive-controls/#div-numbering)) | | ✓ | ✓ | 916 | 5.1.1.2 |
| **2.4.5** | Xác minh rằng một vòng lặp bổ sung của hàm dẫn xuất khóa được thực hiện, dùng giá trị salt là bí mật và chỉ bên xác minh biết. Tạo giá trị salt bằng bộ sinh bit ngẫu nhiên được phê duyệt [SP 800-90Ar1] và cung cấp ít nhất độ mạnh bảo mật tối thiểu được nêu trong bản sửa đổi mới nhất của SP 800-131A. Giá trị salt bí mật PHẢI được lưu trữ tách biệt với các mật khẩu đã băm (ví dụ, trong một thiết bị chuyên dụng như mô-đun bảo mật phần cứng). | | ✓ | ✓ | 916 | 5.1.1.2 |

Khi các tiêu chuẩn của Hoa Kỳ được nhắc đến, có thể dùng tiêu chuẩn khu vực hoặc địa phương thay cho hoặc bổ sung cho tiêu chuẩn Hoa Kỳ khi cần.

## V2.5 Khôi phục thông tin xác thực

| # | Mô tả | L1 | L2 | L3 | CWE | [NIST &sect;](https://pages.nist.gov/800-63-3/sp800-63b.html) |
| :---: | :--- | :---: | :---:| :---: | :---: | :---: |
| **2.5.1** | Xác minh rằng bí mật kích hoạt ban đầu hoặc khôi phục do hệ thống tạo ra không được gửi cho người dùng ở dạng văn bản thuần. ([C6](https://owasp.org/www-project-proactive-controls/#div-numbering)) | ✓ | ✓ | ✓ | 640 | 5.1.1.2 |
| **2.5.2** | Xác minh rằng không có gợi ý mật khẩu hoặc xác thực dựa trên tri thức (cái gọi là "câu hỏi bí mật"). | ✓ | ✓ | ✓ | 640 | 5.1.1.2 |
| **2.5.3** | Xác minh rằng việc khôi phục thông tin xác thực mật khẩu không tiết lộ mật khẩu hiện tại theo bất kỳ cách nào. ([C6](https://owasp.org/www-project-proactive-controls/#div-numbering)) | ✓ | ✓ | ✓ | 640 | 5.1.1.2 |
| **2.5.4** | Xác minh rằng không có tài khoản dùng chung hoặc mặc định (ví dụ "root", "admin" hoặc "sa"). | ✓ | ✓ | ✓ | 16 | 5.1.1.2 / A.3 |
| **2.5.5** | Xác minh rằng nếu một yếu tố xác thực bị thay đổi hoặc thay thế, người dùng được thông báo về sự kiện này. | ✓ | ✓ | ✓ | 304 | 6.1.2.3 |
| **2.5.6** | Xác minh rằng quên mật khẩu và các đường dẫn khôi phục khác dùng cơ chế khôi phục an toàn, chẳng hạn OTP dựa trên thời gian (TOTP) hoặc token mềm khác, thông báo đẩy trên thiết bị di động, hoặc một cơ chế khôi phục ngoại tuyến khác. ([C6](https://owasp.org/www-project-proactive-controls/#div-numbering)) | ✓ | ✓ | ✓ | 640 | 5.1.1.2 |
| **2.5.7** | Xác minh rằng nếu mất các yếu tố xác thực OTP hoặc đa yếu tố, việc chứng minh danh tính được thực hiện ở cùng mức như khi đăng ký ban đầu. | | ✓ | ✓ | 308 | 6.1.2.3 |

## V2.6 Bộ xác minh bí mật tra cứu

Bí mật tra cứu (look up secret) là các danh sách mã bí mật được tạo sẵn, tương tự Số ủy quyền giao dịch (TAN), mã khôi phục của mạng xã hội, hoặc một lưới chứa tập các giá trị ngẫu nhiên. Chúng được phân phối an toàn đến người dùng. Các mã tra cứu này chỉ dùng một lần, và khi đã dùng hết, danh sách bí mật tra cứu bị loại bỏ. Loại bộ xác thực này được coi là "thứ bạn có".

| # | Mô tả | L1 | L2 | L3 | CWE | [NIST &sect;](https://pages.nist.gov/800-63-3/sp800-63b.html) |
| :---: | :--- | :---: | :---:| :---: | :---: | :---: |
| **2.6.1** | Xác minh rằng bí mật tra cứu chỉ có thể dùng một lần. | | ✓ | ✓ | 308 | 5.1.2.2 |
| **2.6.2** | Xác minh rằng bí mật tra cứu có đủ tính ngẫu nhiên (112 bit entropy), hoặc nếu dưới 112 bit entropy, được thêm salt ngẫu nhiên duy nhất 32 bit và băm bằng hàm băm một chiều được phê duyệt. | | ✓ | ✓ | 330 | 5.1.2.2 |
| **2.6.3** | Xác minh rằng bí mật tra cứu chống được các cuộc tấn công ngoại tuyến, chẳng hạn các giá trị có thể đoán trước. | | ✓ | ✓ | 310 | 5.1.2.2 |

## V2.7 Bộ xác minh ngoài băng tần

Trước đây, bộ xác minh ngoài băng tần (out of band) phổ biến là email hoặc SMS chứa liên kết đặt lại mật khẩu. Kẻ tấn công lợi dụng cơ chế yếu này để đặt lại các tài khoản mà chúng chưa kiểm soát, chẳng hạn chiếm tài khoản email của một người và tái sử dụng bất kỳ liên kết đặt lại nào tìm thấy. Có những cách tốt hơn để xử lý xác minh ngoài băng tần.

Bộ xác thực ngoài băng tần an toàn là các thiết bị vật lý có thể giao tiếp với bộ xác minh qua một kênh thứ cấp an toàn. Ví dụ gồm thông báo đẩy đến thiết bị di động. Loại bộ xác thực này được coi là "thứ bạn có". Khi người dùng muốn xác thực, ứng dụng xác minh gửi một thông điệp đến bộ xác thực ngoài băng tần qua kết nối trực tiếp đến bộ xác thực hoặc gián tiếp qua dịch vụ của bên thứ ba. Thông điệp chứa một mã xác thực (thường là số ngẫu nhiên sáu chữ số hoặc hộp thoại phê duyệt dạng modal). Ứng dụng xác minh chờ nhận mã xác thực qua kênh chính và so sánh giá trị băm của giá trị nhận được với giá trị băm của mã xác thực ban đầu. Nếu khớp, bộ xác minh ngoài băng tần có thể coi như người dùng đã xác thực.

ASVS giả định rằng chỉ một số ít lập trình viên sẽ phát triển các bộ xác thực ngoài băng tần mới, chẳng hạn thông báo đẩy, và do đó các biện pháp kiểm soát ASVS sau đây áp dụng cho các bộ xác minh, chẳng hạn API xác thực, ứng dụng và các triển khai đăng nhập một lần (SSO). Nếu phát triển bộ xác thực ngoài băng tần mới, vui lòng tham khảo NIST 800-63B &sect; 5.1.3.1.

Các bộ xác thực ngoài băng tần không an toàn như e-mail và VOIP không được phép. Xác thực PSTN và SMS hiện đang bị NIST "hạn chế" và nên được loại bỏ dần để chuyển sang thông báo đẩy hoặc tương tự. Nếu bạn cần dùng xác thực ngoài băng tần qua điện thoại hoặc SMS, vui lòng xem &sect; 5.1.3.3.

| # | Mô tả | L1 | L2 | L3 | CWE | [NIST &sect;](https://pages.nist.gov/800-63-3/sp800-63b.html) |
| :---: | :--- | :---: | :---:| :---: | :---: | :---: |
| **2.7.1** | Xác minh rằng các bộ xác thực ngoài băng tần dạng văn bản thuần (NIST "bị hạn chế"), chẳng hạn SMS hoặc PSTN, không được cung cấp theo mặc định, và các lựa chọn thay thế mạnh hơn như thông báo đẩy được đưa ra trước. | ✓ | ✓ | ✓ | 287 | 5.1.3.2 |
| **2.7.2** | Xác minh rằng bộ xác minh ngoài băng tần làm hết hạn các yêu cầu, mã hoặc token xác thực ngoài băng tần sau 10 phút. | ✓ | ✓ | ✓ | 287 | 5.1.3.2 |
| **2.7.3** | Xác minh rằng các yêu cầu, mã hoặc token xác thực của bộ xác minh ngoài băng tần chỉ dùng được một lần, và chỉ cho yêu cầu xác thực ban đầu. | ✓ | ✓ | ✓ | 287 | 5.1.3.2 |
| **2.7.4** | Xác minh rằng bộ xác thực ngoài băng tần và bộ xác minh giao tiếp qua một kênh độc lập an toàn. | ✓ | ✓ | ✓ | 523 | 5.1.3.2 |
| **2.7.5** | Xác minh rằng bộ xác minh ngoài băng tần chỉ lưu giữ phiên bản đã băm của mã xác thực. | | ✓ | ✓ | 256 | 5.1.3.2 |
| **2.7.6** | Xác minh rằng mã xác thực ban đầu được tạo bởi bộ sinh số ngẫu nhiên an toàn, chứa ít nhất 20 bit entropy (thường số ngẫu nhiên sáu chữ số là đủ). | | ✓ | ✓ | 310 | 5.1.3.2 |

## V2.8 Bộ xác minh một lần

Mật khẩu dùng một lần (OTP) đơn yếu tố là các token vật lý hoặc token mềm hiển thị một thử thách dùng một lần giả ngẫu nhiên thay đổi liên tục. Các thiết bị này khiến phishing (mạo danh) trở nên khó khăn, nhưng không phải không thể. Loại bộ xác thực này được coi là "thứ bạn có". Token đa yếu tố tương tự OTP đơn yếu tố, nhưng yêu cầu nhập mã PIN hợp lệ, mở khóa sinh trắc học, cắm USB hoặc ghép nối NFC hoặc một giá trị bổ sung nào đó (chẳng hạn máy tính ký giao dịch) để tạo ra OTP cuối cùng.

| # | Mô tả | L1 | L2 | L3 | CWE | [NIST &sect;](https://pages.nist.gov/800-63-3/sp800-63b.html) |
| :---: | :--- | :---: | :---:| :---: | :---: | :---: |
| **2.8.1** | Xác minh rằng OTP dựa trên thời gian có thời gian tồn tại được xác định trước khi hết hạn. | ✓ | ✓ | ✓ | 613 | 5.1.4.2 / 5.1.5.2 |
| **2.8.2** | Xác minh rằng các khóa đối xứng dùng để xác minh OTP được gửi lên được bảo vệ nghiêm ngặt, chẳng hạn dùng mô-đun bảo mật phần cứng hoặc kho lưu trữ khóa dựa trên hệ điều hành an toàn. | | ✓ | ✓ | 320 | 5.1.4.2 / 5.1.5.2|
| **2.8.3** | Xác minh rằng các thuật toán mật mã được phê duyệt được sử dụng trong việc tạo, khởi tạo (seeding) và xác minh OTP. | | ✓ | ✓ | 326 | 5.1.4.2 / 5.1.5.2 |
| **2.8.4** | Xác minh rằng OTP dựa trên thời gian chỉ có thể dùng một lần trong khoảng thời gian hiệu lực. | | ✓ | ✓ | 287 | 5.1.4.2 / 5.1.5.2 |
| **2.8.5** | Xác minh rằng nếu một token OTP đa yếu tố dựa trên thời gian bị dùng lại trong khoảng thời gian hiệu lực, việc đó được ghi nhật ký và bị từ chối, đồng thời gửi thông báo an toàn đến người giữ thiết bị. | | ✓ | ✓ | 287 | 5.1.5.2 |
| **2.8.6** | Xác minh rằng bộ tạo OTP đơn yếu tố vật lý có thể bị thu hồi trong trường hợp bị đánh cắp hoặc mất. Bảo đảm việc thu hồi có hiệu lực ngay lập tức trên các phiên đang đăng nhập, bất kể vị trí. | | ✓ | ✓ | 613 | 5.2.1 |
| **2.8.7** | Xác minh rằng bộ xác thực sinh trắc học chỉ được dùng làm yếu tố thứ cấp kết hợp với một thứ bạn có hoặc một thứ bạn biết. | | o | ✓ | 308 | 5.2.3 |

## V2.9 Bộ xác minh mật mã

Khóa bảo mật mật mã là thẻ thông minh hoặc khóa FIDO, trong đó người dùng phải cắm hoặc ghép nối thiết bị mật mã với máy tính để hoàn tất xác thực. Bộ xác minh gửi một nonce thử thách đến các thiết bị hoặc phần mềm mật mã, và thiết bị hoặc phần mềm tính toán phản hồi dựa trên một khóa mật mã được lưu trữ an toàn.

Các yêu cầu đối với thiết bị và phần mềm mật mã đơn yếu tố, và thiết bị và phần mềm mật mã đa yếu tố là như nhau, vì việc xác minh bộ xác thực mật mã chứng minh sự sở hữu yếu tố xác thực.

| # | Mô tả | L1 | L2 | L3 | CWE | [NIST &sect;](https://pages.nist.gov/800-63-3/sp800-63b.html) |
| :---: | :--- | :---: | :---:| :---: | :---: | :---: |
| **2.9.1** | Xác minh rằng các khóa mật mã dùng trong xác minh được lưu trữ an toàn và được bảo vệ khỏi bị tiết lộ, chẳng hạn dùng Trusted Platform Module (TPM) hoặc Hardware Security Module (HSM), hoặc một dịch vụ HĐH có thể dùng kho lưu trữ an toàn này. | | ✓ | ✓ | 320 | 5.1.7.2 |
| **2.9.2** | Xác minh rằng nonce thử thách có độ dài ít nhất 64 bit, và là duy nhất về mặt thống kê hoặc duy nhất trong suốt vòng đời của thiết bị mật mã. | | ✓ | ✓ | 330 | 5.1.7.2 |
| **2.9.3** | Xác minh rằng các thuật toán mật mã được phê duyệt được sử dụng trong việc tạo, khởi tạo và xác minh. | | ✓ | ✓ | 327 | 5.1.7.2 |

## V2.10 Xác thực dịch vụ

Phần này không thể kiểm thử xâm nhập, nên không có yêu cầu L1 nào. Tuy nhiên, nếu dùng trong đánh giá kiến trúc, lập trình hoặc đánh giá mã an toàn, vui lòng giả định rằng phần mềm (chẳng hạn Java Key Store) là yêu cầu tối thiểu ở L1. Lưu trữ bí mật dạng văn bản thuần là không chấp nhận được trong bất kỳ trường hợp nào.

| # | Mô tả | L1 | L2 | L3 | CWE | [NIST &sect;](https://pages.nist.gov/800-63-3/sp800-63b.html) |
| :---: | :--- | :---: | :---:| :---: | :---: | :---: |
| **2.10.1** | Xác minh rằng các bí mật nội bộ giữa các dịch vụ không dựa vào thông tin xác thực không thay đổi như mật khẩu, khóa API hoặc tài khoản dùng chung có đặc quyền. | | OS assisted | HSM | 287 | 5.1.1.1 |
| **2.10.2** | Xác minh rằng nếu cần mật khẩu cho xác thực dịch vụ, tài khoản dịch vụ được dùng không phải là thông tin xác thực mặc định. (ví dụ root/root hoặc admin/admin là mặc định ở một số dịch vụ khi cài đặt). | | OS assisted | HSM | 255 | 5.1.1.1 |
| **2.10.3** | Xác minh rằng mật khẩu được lưu trữ với mức bảo vệ đủ để ngăn các cuộc tấn công khôi phục ngoại tuyến, bao gồm truy cập hệ thống cục bộ. | | OS assisted | HSM | 522 | 5.1.1.1 |
| **2.10.4** | Xác minh rằng mật khẩu, tích hợp với cơ sở dữ liệu và hệ thống bên thứ ba, seed và bí mật nội bộ, và khóa API được quản lý an toàn và không nằm trong mã nguồn hoặc được lưu trong các kho mã nguồn. Việc lưu trữ như vậy NÊN chống được tấn công ngoại tuyến. Khuyến nghị dùng kho khóa phần mềm an toàn (L1), TPM phần cứng, hoặc HSM (L3) để lưu trữ mật khẩu. | | OS assisted | HSM | 798 | |

## Yêu cầu bổ sung của các cơ quan Hoa Kỳ

Các cơ quan Hoa Kỳ có các yêu cầu bắt buộc liên quan đến NIST 800-63. Application Security Verification Standard luôn tập trung vào 80% các biện pháp kiểm soát áp dụng cho gần 100% ứng dụng, chứ không phải 20% cuối cùng của các biện pháp kiểm soát nâng cao hoặc có phạm vi áp dụng hạn chế. Do đó, ASVS là một tập con chặt chẽ của NIST 800-63, đặc biệt đối với các phân loại IAL1/2 và AAL1/2, nhưng chưa đủ toàn diện, nhất là đối với các phân loại IAL3/AAL3.

Chúng tôi đặc biệt khuyến nghị các cơ quan chính phủ Hoa Kỳ xem xét và triển khai NIST 800-63 một cách đầy đủ.

## Bảng thuật ngữ

| Thuật ngữ | Ý nghĩa |
| -- | -- |
| CSP | Credential Service Provider (Nhà cung cấp dịch vụ thông tin xác thực), còn gọi là Identity Provider (Nhà cung cấp danh tính) |
| Authenticator (Bộ xác thực) | Mã xác thực mật khẩu, token, MFA, khẳng định liên kết (federated assertion), v.v. |
| Verifier (Bộ xác minh) | "Một thực thể xác minh danh tính của bên yêu cầu bằng cách xác minh việc bên yêu cầu sở hữu và kiểm soát một hoặc hai bộ xác thực thông qua một giao thức xác thực. Để làm điều này, bộ xác minh cũng có thể cần xác thực các thông tin xác thực liên kết (các) bộ xác thực với định danh của người đăng ký và kiểm tra trạng thái của chúng" |
| OTP | Mật khẩu dùng một lần (One-time password) |
| SFA | Bộ xác thực đơn yếu tố, chẳng hạn thứ bạn biết (bí mật ghi nhớ, mật khẩu, cụm từ mật khẩu, mã PIN), thứ bạn là (sinh trắc học, vân tay, quét khuôn mặt), hoặc thứ bạn có (token OTP, thiết bị mật mã như thẻ thông minh), |
| MFA | Xác thực đa yếu tố, bao gồm hai hoặc nhiều yếu tố đơn |

## Tài liệu tham khảo

Để biết thêm thông tin, xem thêm:

* [NIST 800-63 - Digital Identity Guidelines](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-63-3.pdf)
* [NIST 800-63 A - Enrollment and Identity Proofing](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-63a.pdf)
* [NIST 800-63 B - Authentication and Lifecycle Management](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-63b.pdf)
* [NIST 800-63 C - Federation and Assertions](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-63c.pdf)
* [NIST 800-63 FAQ](https://pages.nist.gov/800-63-FAQ/)
* [OWASP Testing Guide 4.0: Testing for Authentication](https://owasp.org/www-project-web-security-testing-guide/v41/4-Web_Application_Security_Testing/04-Authentication_Testing/README.html)
* [OWASP Cheat Sheet - Password storage](https://cheatsheetseries.owasp.org/cheatsheets/Password_Storage_Cheat_Sheet.html)
* [OWASP Cheat Sheet - Forgot password](https://cheatsheetseries.owasp.org/cheatsheets/Forgot_Password_Cheat_Sheet.html)
* [OWASP Cheat Sheet - Choosing and using security questions](https://cheatsheetseries.owasp.org/cheatsheets/Choosing_and_Using_Security_Questions_Cheat_Sheet.html)
