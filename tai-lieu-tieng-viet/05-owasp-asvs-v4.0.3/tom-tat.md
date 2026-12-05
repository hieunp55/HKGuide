# Tóm tắt thực hành OWASP ASVS 4.0.3

Đây là bản tóm tắt tiếng Việt (diễn giải, không phải bản dịch chính thức) của OWASP Application Security Verification Standard (ASVS) phiên bản 4.0.3, tháng 10/2021. Nội dung đã đối chiếu với 22 file Markdown cục bộ trong `sources/owasp-asvs-v4.0.3/en`. Khi cần câu chữ chính xác của từng yêu cầu, xem bản gốc.

## 1. Nguồn và giấy phép

- Nguồn gốc: <https://github.com/OWASP/ASVS/tree/v4.0.3/4.0/en>
- Giấy phép ghi trong `0x01-Frontispiece.md`: "Copyright © 2008-2021 The OWASP Foundation", phát hành theo [Creative Commons Attribution ShareAlike 3.0](https://creativecommons.org/licenses/by-sa/3.0/). Khi dùng lại hoặc phân phối phải ghi nguồn, nêu rõ điều khoản giấy phép và giữ cùng giấy phép (ShareAlike) cho tác phẩm phái sinh.
- Tài liệu này là tác phẩm phái sinh (tóm tắt, diễn giải) của ASVS 4.0.3 nên áp dụng cùng điều kiện CC BY-SA 3.0. Tài liệu này không do OWASP kiểm duyệt hay chứng nhận.
- Trưởng dự án (theo Frontispiece): Andrew van der Stock, Daniel Cuthbert, Jim Manico, Josh C Grossman, Elar Lang. Danh sách đầy đủ người đóng góp nằm trong `0x01-Frontispiece.md`.

### 22 file nguồn đã đối chiếu

| Nhóm | File |
|---|---|
| Mở đầu | `0x00-Header.md`, `0x01-Frontispiece.md`, `0x02-Preface.md`, `0x03-Using-ASVS.md`, `0x04-Assessment_and_Certification.md` |
| Chương V1-V14 | `0x10-V1-Architecture.md`, `0x11-V2-Authentication.md`, `0x12-V3-Session-management.md`, `0x12-V4-Access-Control.md`, `0x13-V5-Validation-Sanitization-Encoding.md`, `0x14-V6-Cryptography.md`, `0x15-V7-Error-Logging.md`, `0x16-V8-Data-Protection.md`, `0x17-V9-Communications.md`, `0x18-V10-Malicious.md`, `0x19-V11-BusLogic.md`, `0x20-V12-Files-Resources.md`, `0x21-V13-API.md`, `0x22-V14-Config.md` |
| Phụ lục | `0x90-Appendix-A_Glossary.md`, `0x91-Appendix-B_References.md`, `0x93-Appendix-C_IoT.md` |

## 2. ASVS là gì và dùng thế nào

- ASVS là danh sách yêu cầu bảo mật ứng dụng (web app và web service) để kiến trúc sư, lập trình viên, tester, nhà cung cấp công cụ và bên mua dùng chung khi xác định, xây dựng, kiểm thử và xác minh ứng dụng an toàn.
- Hai mục tiêu chính: giúp tổ chức phát triển và duy trì ứng dụng an toàn; giúp nhà cung cấp dịch vụ/công cụ bảo mật và khách hàng thống nhất yêu cầu.
- Bản 4.0.3 chỉ sửa lỗi chính tả và làm rõ yêu cầu, không thêm hay siết yêu cầu (một số yêu cầu có thể được nới nhẹ, một số yêu cầu trùng lặp bị bỏ nhưng không đánh số lại).
- Mỗi yêu cầu có mã dạng `<chương>.<mục>.<yêu cầu>`, ví dụ `1.11.3`. Nên trích dẫn kèm phiên bản, ví dụ `v4.0.3-1.11.3`, vì mã có thể đổi giữa các phiên bản. Chữ `v` viết thường.
- Mỗi bảng yêu cầu có cột L1/L2/L3 (mức áp dụng) và CWE (mã điểm yếu tương ứng, không phải yêu cầu nào cũng có).
- Cách dùng khuyến nghị: lấy ASVS làm khung để tạo checklist lập trình an toàn riêng cho ứng dụng, nền tảng hoặc tổ chức.

## 3. Chọn mức L1 / L2 / L3

| Mức | Dùng khi | Đặc điểm theo nguồn |
|---|---|---|
| L1 | Mức tối thiểu cho mọi ứng dụng; bước đầu, kiểm tra tự động, hoặc nhìn toàn danh mục ứng dụng; ứng dụng không xử lý dữ liệu nhạy cảm | Chống các lỗ hổng dễ phát hiện, thuộc OWASP Top 10 và checklist tương tự. Là mức duy nhất kiểm thử xâm nhập được hoàn toàn bằng người mà không cần tài liệu hay mã nguồn |
| L2 | Mức khuyến nghị cho phần lớn ứng dụng; ứng dụng có dữ liệu nhạy cảm cần bảo vệ (ví dụ giao dịch B2B quan trọng, thông tin y tế, chức năng nghiệp vụ nhạy cảm) | Kiểm soát có mặt, hiệu quả và được dùng trong ứng dụng; chống phần lớn rủi ro phần mềm hiện nay |
| L3 | Ứng dụng giá trị cao, an toàn cao hoặc cần độ tin cậy cao nhất (giao dịch giá trị lớn, dữ liệu y tế nhạy cảm, hạ tầng trọng yếu) | Yêu cầu phân tích sâu hơn về kiến trúc, mã và kiểm thử; mô-đun hoá hợp lý, mỗi mô-đun tự chịu trách nhiệm bảo mật (phòng thủ nhiều lớp) và có tài liệu |

Cách chọn trên thực tế (diễn giải từ nguồn):

1. Đánh giá rủi ro riêng của tổ chức (đặc thù ngành, tài sản thông tin, yêu cầu pháp lý, động cơ của kẻ tấn công), rồi chọn mức. Nguồn nhấn mạnh đây là quyết định theo rủi ro và yêu cầu kinh doanh.
2. Mặc định chọn L2 nếu ứng dụng xử lý dữ liệu nhạy cảm. Chỉ dừng ở L1 khi dữ liệu không nhạy cảm; nguồn lưu ý nếu dữ liệu có giá trị cao thì hiếm khi nên dừng ở L1.
3. Chọn L3 khi sự cố có thể ảnh hưởng nghiêm trọng tới hoạt động hoặc sự tồn tại của tổ chức.
4. Có thể bắt đầu từ L1, tìm kiểm soát còn thiếu, tạo ticket vào backlog rồi tiến dần lên mức cao hơn.
5. Mức có thể khác nhau theo ứng dụng trong cùng danh mục. Nếu tuỳ biến (fork) mức cho từng miền rủi ro, phải giữ truy vết để yêu cầu có cùng ý nghĩa với bản chuẩn.

Lưu ý về phương pháp: công cụ tự động không hoàn thành được quá nửa ASVS nếu thiếu người; kiểm thử logic nghiệp vụ và kiểm soát truy cập cần người thực hiện (nên chuyển thành unit/integration test). Nguồn khuyến khích dùng SAST/DAST trong pipeline và không khuyến khích kiểm thử "hộp đen" thuần túy ngay cả ở L1.

## 4. Giới hạn của đánh giá và tuyên bố chứng nhận

- OWASP không chứng nhận nhà cung cấp, bên kiểm tra (verifier) hay phần mềm nào. Mọi tuyên bố "chứng nhận ASVS", dấu tin cậy (trust mark) đều không được OWASP thẩm định hay đăng ký; cần thận trọng với bên thứ ba tuyên bố như vậy. Tổ chức vẫn được cung cấp dịch vụ đánh giá, miễn là không nói là chứng nhận chính thức của OWASP.
- Báo cáo của bên đánh giá phải nêu phạm vi (đặc biệt nếu thành phần quan trọng như SSO nằm ngoài phạm vi), tóm tắt kết quả cả đạt lẫn không đạt, kèm hướng khắc phục. Không chỉ liệt kê lỗi.
- Yêu cầu không áp dụng được (ví dụ API không trạng thái, không có client thì nhiều yêu cầu V3 không áp dụng) vẫn có thể được tuyên bố tuân thủ đầy đủ, nhưng báo cáo phải ghi rõ lý do không áp dụng.
- Phải lưu bằng chứng kiểm thử (work paper, ảnh chụp/video, script, log proxy, ghi chú). Chạy công cụ rồi báo các lỗi tìm thấy là chưa đủ để chứng minh đã kiểm thử mọi yêu cầu ở mức đó.
- Phải nêu phương pháp kiểm thử đã dùng (pentest, rà soát mã, v.v.). Công cụ tự động chỉ phủ phần lớn L1 và không thể hoàn tất ASVS một mình.
- L1 kiểm thử xâm nhập được mà không cần mã nguồn/tài liệu, trừ hai yêu cầu logging cần phỏng vấn hoặc bằng chứng khác. Với L2/L3, cần truy cập nhà phát triển, tài liệu, mã nguồn và môi trường test dữ liệu không phải production ("hybrid review").
- Hệ quả cho tài liệu này: không được viết "đạt ASVS L2" hay "được OWASP chứng nhận" nếu chưa có báo cáo đánh giá có phạm vi, phương pháp và bằng chứng. Có thể viết "đối chiếu theo ASVS v4.0.3 mức Lx" kèm phạm vi.

Các cách dùng khác nguồn nêu: hướng dẫn kiến trúc bảo mật chi tiết, thay checklist lập trình an toàn có sẵn, định hướng unit/integration test tự động, đào tạo phát triển an toàn, thúc đẩy bảo mật trong agile (biến yêu cầu thiếu thành task backlog), và làm khung mua sắm phần mềm (bên mua yêu cầu phần mềm đạt mức ASVS X và bên bán chứng minh).

## 5. Các chương V1-V14

Mục tiêu lấy từ phần "Control Objective" của từng chương. Ví dụ bằng chứng là gợi ý thực hành để chuẩn bị hồ sơ, không phải danh sách bắt buộc của ASVS.

| Chương | Mục tiêu | Ví dụ bằng chứng |
|---|---|---|
| V1 Kiến trúc, thiết kế, mô hình hoá đe doạ | Đưa tư duy kiến trúc bảo mật vào vòng đời phát triển (shift left): khả dụng, bí mật, toàn vẹn xử lý, chống chối bỏ, riêng tư. Các mục V1.1-V1.14 là kiến trúc cho SDLC, xác thực, phiên, kiểm soát truy cập, vào/ra, mật mã, log, dữ liệu, truyền thông, mã độc, logic nghiệp vụ, upload file, API, cấu hình | Tài liệu SDLC an toàn, sơ đồ kiến trúc và luồng dữ liệu, kết quả threat modeling, danh mục thành phần dùng chung |
| V2 Xác thực | Xác nhận danh tính người/thiết bị, chống mạo danh và chặn việc thu hồi hay đánh cắp mật khẩu. Căn theo NIST 800-63b (có mục chọn mức AAL). Gồm mật khẩu, vòng đời authenticator, lưu trữ credential, khôi phục, look-up secret, out-of-band, OTP, xác thực mật mã, xác thực dịch vụ | Chính sách mật khẩu/MFA, cấu hình IdP, quy trình khôi phục tài khoản, cấu hình băm mật khẩu, kết quả test đăng nhập |
| V3 Quản lý phiên | Phiên duy nhất cho từng cá nhân, không đoán/chia sẻ được; bị huỷ khi không còn cần và hết hạn khi không hoạt động. Gồm ràng buộc phiên, kết thúc phiên, cookie, token (JWT), xác thực lại liên kết, phòng thủ các tấn công quản lý phiên | Cấu hình cookie/token, thời gian hết hạn phiên, kết quả test đăng xuất và thu hồi token |
| V4 Kiểm soát truy cập | Chỉ người được phép mới truy cập tài nguyên; người dùng gắn với vai trò và quyền rõ ràng; metadata vai trò/quyền được bảo vệ khỏi phát lại và sửa đổi. Quy tắc áp dụng ở tầng dịch vụ tin cậy | Ma trận vai trò-quyền, tài liệu chính sách truy cập, test phân quyền tự động theo vai trò |
| V5 Kiểm tra hợp lệ, làm sạch, mã hoá | Có pipeline thống nhất để phòng injection: dữ liệu vào có kiểu, được kiểm tra khoảng/độ dài (allow list); dữ liệu ra mã hoá theo ngữ cảnh gần trình thông dịch nhất. Ưu tiên API an toàn như truy vấn tham số hoá và template tự escape. Gồm cả bộ nhớ/chuỗi, giải tuần tự hoá | Chuẩn mã hoá input/output, kết quả SAST, đoạn mã dùng truy vấn tham số hoá, test đơn vị validate |
| V6 Mật mã lưu trữ | Mô-đun mật mã lỗi theo hướng an toàn; dùng bộ sinh số ngẫu nhiên phù hợp; quản lý khoá an toàn. Gồm phân loại dữ liệu, thuật toán, giá trị ngẫu nhiên, quản lý bí mật | Bảng phân loại dữ liệu, danh mục thuật toán/khoá được phê duyệt, quy trình quản lý khoá/KMS, quy trình xoay vòng khoá |
| V7 Xử lý lỗi và log | Cung cấp thông tin hữu ích cho người dùng, quản trị và ứng phó sự cố; log chất lượng cao, không thu thập dữ liệu nhạy cảm không cần thiết, có thời hạn lưu trữ, được bảo vệ; lỗi không lộ thông tin thừa. Gồm nội dung log, xử lý log, bảo vệ log, xử lý lỗi | Chuẩn log, mẫu log đã che dữ liệu nhạy cảm, cấu hình tập trung/bảo vệ log, chính sách lưu trữ, mẫu thông báo lỗi chung chung |
| V8 Bảo vệ dữ liệu | Bảo vệ bí mật, toàn vẹn, khả dụng của dữ liệu, giả định thiết bị người dùng có thể bị xâm phạm. Gồm bảo vệ dữ liệu chung, phía client, dữ liệu riêng tư nhạy cảm | Phân loại dữ liệu và quy tắc xử lý, cấu hình cache/header, chính sách lưu giữ và xoá, tài liệu quyền riêng tư |
| V9 Truyền thông | Yêu cầu TLS hoặc mã hoá mạnh bất kể độ nhạy cảm, theo hướng dẫn cấu hình hiện hành, vô hiệu thuật toán/cipher yếu hoặc sắp bị loại. Gồm truyền thông client và server | Báo cáo cấu hình TLS, danh sách cipher/phiên bản, cấu hình chứng chỉ, cấu hình TLS giữa các dịch vụ nội bộ |
| V10 Mã độc | Mã không có bom hẹn giờ, không kết nối ra đích trái phép, không có cửa hậu hay mã trái phép. Nguồn nêu rõ không thể chứng minh tuyệt đối, chỉ nỗ lực tối đa. Gồm toàn vẹn mã, tìm mã độc, toàn vẹn ứng dụng | Quy trình code review, kiểm soát thay đổi, quản lý quyền repo, quy tắc ký/kiểm tra toàn vẹn bản phát hành |
| V11 Logic nghiệp vụ | Luồng nghiệp vụ tuần tự, không bỏ qua bước; có giới hạn để phát hiện/ngăn tự động hoá lạm dụng; luồng giá trị cao đã xét abuse case và các đe doạ giả mạo, sửa đổi, lộ thông tin, nâng quyền | Mô hình đe doạ cho luồng nghiệp vụ, tài liệu giới hạn nghiệp vụ, test tích hợp cho thứ tự bước và giới hạn |
| V12 File và tài nguyên | Dữ liệu file không tin cậy được xử lý an toàn và lưu ngoài web root với quyền hạn chế. Gồm upload, toàn vẹn file, thực thi file, lưu trữ, tải xuống, chống SSRF | Cấu hình giới hạn kích thước/loại file, vị trí lưu và phân quyền, quy trình quét file, danh sách đích được phép gọi ra ngoài |
| V13 API và web service | API (JSON/XML/GraphQL, gồm cloud và serverless) có xác thực, quản lý phiên, phân quyền đầy đủ; mọi tham số đi từ mức tin cậy thấp lên cao đều được kiểm tra. Đọc cùng các chương khác. Gồm web service chung, REST, SOAP, GraphQL | Đặc tả API (OpenAPI/schema), cấu hình xác thực/phân quyền ở gateway, test validate schema, giới hạn truy vấn |
| V14 Cấu hình | Môi trường build an toàn, lặp lại được, tự động hoá; quản lý thư viện/phụ thuộc/cấu hình sao cho không dùng thành phần lỗi thời hoặc không an toàn; cấu hình mặc định an toàn khi ra Internet. Gồm build/deploy, phụ thuộc, lộ thông tin ngoài ý muốn, HTTP security headers, kiểm tra header yêu cầu | Cấu hình pipeline CI/CD, báo cáo quét phụ thuộc/SBOM, tiêu chuẩn hardening, kết quả kiểm tra header, quy trình quản lý thay đổi cấu hình |

Ghi chú khớp với nguồn:
- Các chương V2, V3 (và V4 ở mức thấp hơn) là tập con tương thích của NIST 800-63b. Cần tuân thủ đầy đủ NIST 800-63 thì phải đọc chính tiêu chuẩn đó.
- Nếu ứng dụng không dùng một công nghệ (ví dụ JWT), toàn bộ mục tương ứng không áp dụng; ghi lý do trong báo cáo.
- V10 và các yêu cầu kiến trúc (V1) là phần khó kiểm thử bằng test tự động hơn cả; nguồn nêu kiến trúc và mã độc là ngoại lệ về khả năng kiểm thử.
- Danh sách yêu cầu cụ thể (số hiệu, mức L1/L2/L3, CWE) có trong từng file chương; hãy trích dẫn theo dạng `v4.0.3-<mã>`.

## 6. Phạm vi các phụ lục

| Phụ lục | Nội dung | Cách dùng |
|---|---|---|
| A. Glossary | Bảng thuật ngữ (ví dụ ASLR, allow list, application security verification) | Tra cứu khi báo cáo cần thống nhất thuật ngữ |
| B. References | Danh sách tham chiếu: các dự án lõi của OWASP, Cheat Sheet Series, dự án di động, IoT, serverless và nguồn khác | Tài liệu hỗ trợ triển khai, không phải yêu cầu để đánh giá |
| C. IoT | Bản xem trước yêu cầu cho IoT/nhúng (34 mục, C.1–C.34), cột L1/L2/L3 và "Since". Mục tiêu: kiểm soát trên thiết bị tương đương server, dữ liệu nhạy cảm lưu bằng bảo mật phần cứng, dữ liệu truyền ra dùng TLS | Nguồn khuyên dùng dự án OWASP IoT chính thức; chỉ áp dụng khi sản phẩm có thiết bị nhúng/firmware, ngoài ra không thuộc phạm vi V1-V14 |

Chương di động đã được bỏ khỏi ASVS 4.0 và chuyển sang MASVS (Mobile Application Security Verification Standard). ASVS 4.0 tập trung vào ứng dụng web và web service.

## 7. Gợi ý sử dụng trong dự án

1. Xác định mức (mục 3) và phạm vi hệ thống, ghi rõ thành phần nằm ngoài phạm vi.
2. Lập bảng theo dõi từng yêu cầu: mã `v4.0.3-x.y.z`, trạng thái (đạt/không đạt/không áp dụng + lý do), bằng chứng, người chịu trách nhiệm.
3. Chuyển yêu cầu còn thiếu thành task backlog; tự động hoá bằng unit/integration test và SAST/DAST khi có thể.
4. Ghi phương pháp kiểm thử và lưu bằng chứng; xem mục 4 trước khi đưa ra bất kỳ tuyên bố tuân thủ nào.
