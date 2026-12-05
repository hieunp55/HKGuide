# OWASP ASVS 4.0.3 – Bản dịch tiếng Việt đầy đủ

Bản tiếng Việt không chính thức, phái sinh từ [OWASP ASVS v4.0.3](https://github.com/OWASP/ASVS/tree/v4.0.3/4.0/en). © 2008–2021 The OWASP Foundation. [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0/).

## Mục lục

- [Tiêu chuẩn xác minh an toàn ứng dụng OWASP (ASVS) 4.0.3](#phan-1)
- [Frontispiece (Trang đầu)](#phan-2)
- [Lời nói đầu (Preface)](#phan-3)
- [Sử dụng ASVS (Using the ASVS)](#phan-4)
- [Đánh giá và Chứng nhận (Assessment and Certification)](#phan-5)
- [V1 Kiến trúc, Thiết kế và Mô hình hóa mối đe dọa](#phan-6)
- [V2 Xác thực](#phan-7)
- [V3 Quản lý phiên](#phan-8)
- [V4 Kiểm soát truy cập](#phan-9)
- [V5 Xác thực đầu vào, Làm sạch và Mã hóa đầu ra](#phan-10)
- [V6 Mật mã lưu trữ](#phan-11)
- [V7 Xử lý lỗi và Ghi nhật ký](#phan-12)
- [V8 Bảo vệ dữ liệu](#phan-13)
- [V9 Truyền thông](#phan-14)
- [V10 Mã độc](#phan-15)
- [V11 Logic nghiệp vụ](#phan-16)
- [V12 Tệp và Tài nguyên](#phan-17)
- [V13 API và Dịch vụ Web](#phan-18)
- [V14 Cấu hình](#phan-19)
- [Phụ lục A: Thuật ngữ (Glossary)](#phan-20)
- [Phụ lục B: Tài liệu tham khảo (References)](#phan-21)
- [Phụ lục C: Các yêu cầu xác minh Internet of Things (Internet of Things Verification Requirements)](#phan-22)

<a id="phan-1"></a>

#

![OWASP LOGO](../../sources/owasp-asvs-v4.0.3/images/owasp_logo_1c_notext.png)

# Tiêu chuẩn xác minh an toàn ứng dụng OWASP (ASVS) 4.0.3

## Bản chính thức

Tháng 10 năm 2021

---

<a id="phan-2"></a>

# Frontispiece (Trang đầu)

## Giới thiệu về Tiêu chuẩn

Application Security Verification Standard (Tiêu chuẩn Xác minh An toàn Ứng dụng) là danh sách các yêu cầu hoặc phép kiểm thử an toàn ứng dụng mà kiến trúc sư, lập trình viên, kiểm thử viên, chuyên gia bảo mật, nhà cung cấp công cụ và người dùng có thể sử dụng để xác định, xây dựng, kiểm thử và xác minh các ứng dụng an toàn.

## Bản quyền và Giấy phép

Phiên bản 4.0.3, tháng 10 năm 2021

![license](../../sources/owasp-asvs-v4.0.3/images/license.png)

Copyright © 2008-2021 The OWASP Foundation. Tài liệu này được phát hành theo [giấy phép Creative Commons Attribution ShareAlike 3.0](https://creativecommons.org/licenses/by-sa/3.0/). Khi tái sử dụng hoặc phân phối, bạn phải nêu rõ cho người khác các điều khoản giấy phép của tác phẩm này.

## Trưởng dự án (Project Leads)

|                      	|                 	|            	|
|----------------------	|-----------------	|------------	|
| Andrew van der Stock 	| Daniel Cuthbert 	| Jim Manico 	|
| Josh C Grossman      	| Elar Lang     	|            	|

## Những người đóng góp chính (Major Contributors)

|                	|                	|                   	|
|----------------	|----------------	|-------------------	|
| Abhay Bhargav  	| Benedikt Bauer 	| Osama Elnaggar    	|
| Ralph Andalis 	| Ron Perris     	| Sjoerd Langkemper 	|
| Tonimir Kisasondi |               	|                   	|

## Những người đóng góp và rà soát khác (Other Contributors and Reviewers)

|                     |                    |                   |                  |                   |
| ------------------- | ------------------ | ----------------- | ---------------- | ----------------- |
| Aaron Guzman        | Alina Vasiljeva    | Andreas Kurtz     | Anthony Weems    | Barbara Schachner |
| Christian Heinrich  | Christopher Loessl | Clément Notin     | Dan Cornell      | Daniël Geerts     |
| David Clarke        | David Johansson    | David Quisenberry | Elie Saad        | Erlend Oftedal    |
| Fatih Ersinadim     | Filip van Laenen   | Geoff Baskwill    | Glenn ten Cate   | Grant Ongers      |
| hello7s             | Isaac Lewis        | Jacob Salassi     | James Sulinski   | Jason Axley       |
| Jason Morrow        | Javier Dominguez   | Jet Anderson      | jeurgen          | Jim Newman        |
| Jonathan Schnittger | Joseph Kerby       | Kelby Ludwig      | Lars Haulin      | Lewis Ardern      |
| Liam Smit           | lyz-code           | Marc Aubry        | Marco Schnüriger | Mark Burnett      |
| Philippe De Ryck    | Ravi Balla         | Rick Mitchell     | Riotaro Okada    | Robin Wood        |
| Rogan Dawes         | Ryan Goltry        | Sajjad Pourali    | Serg Belkommen   | Siim Puustusmaa   |
| Ståle Pettersen     | Stuart Gunter      | Tal Argoni        | Tim Hemel        | Tomasz Wrobel     |
| Vincent De Schutter | Mike Jang          |                   |                  |                   |



Nếu danh sách ghi nhận đóng góp cho bản 4.0.3 ở trên thiếu tên của bạn, vui lòng tạo ticket trên GitHub để được ghi nhận trong các bản cập nhật sau.

Application Security Verification Standard được xây dựng trên nền tảng công sức của những người tham gia từ ASVS 1.0 năm 2008 đến 3.0 năm 2016. Phần lớn cấu trúc và các hạng mục xác minh còn có trong ASVS hiện nay ban đầu do Mike Boberski, Jeff Williams và Dave Wichers viết, nhưng còn rất nhiều người đóng góp khác. Xin cảm ơn tất cả những người đã tham gia trước đây. Để xem danh sách đầy đủ những người đã đóng góp cho các phiên bản trước, vui lòng tham khảo từng phiên bản đó.

---

<a id="phan-3"></a>

# Lời nói đầu (Preface)

Chào mừng bạn đến với Application Security Verification Standard (ASVS) phiên bản 4.0. ASVS là nỗ lực do cộng đồng dẫn dắt nhằm xây dựng một khuôn khổ các yêu cầu và biện pháp kiểm soát an toàn, tập trung vào việc xác định các biện pháp kiểm soát an toàn chức năng và phi chức năng cần có khi thiết kế, phát triển và kiểm thử các ứng dụng web và dịch vụ web hiện đại.

Phiên bản 4.0.3 là bản vá nhỏ thứ ba của v4.0, nhằm sửa lỗi chính tả và làm các yêu cầu rõ ràng hơn mà không tạo thay đổi gây phá vỡ, chẳng hạn thay đổi đáng kể, tăng cường hoặc bổ sung yêu cầu. Tuy nhiên, một số yêu cầu có thể đã được nới lỏng đôi chút khi chúng tôi thấy phù hợp, và một số yêu cầu hoàn toàn dư thừa đã bị loại bỏ (nhưng không đánh số lại).

ASVS v4.0 là kết quả của nỗ lực cộng đồng và phản hồi từ ngành trong suốt thập kỷ qua. Chúng tôi đã cố gắng giúp việc áp dụng ASVS dễ dàng hơn cho nhiều trường hợp sử dụng khác nhau trong mọi vòng đời phát triển phần mềm an toàn.

Chúng tôi cho rằng có lẽ sẽ không bao giờ đạt được sự đồng thuận 100% về nội dung của bất kỳ tiêu chuẩn ứng dụng web nào, kể cả ASVS. Phân tích rủi ro luôn mang tính chủ quan ở một mức độ nào đó, điều này tạo ra thách thức khi cố khái quát hóa trong một tiêu chuẩn dùng chung cho mọi trường hợp. Tuy nhiên, chúng tôi hy vọng các cập nhật mới nhất trong phiên bản này là một bước đi đúng hướng và làm phong phú thêm các khái niệm được giới thiệu trong tiêu chuẩn quan trọng của ngành này.

## Điểm mới trong 4.0

Thay đổi đáng kể nhất của phiên bản này là việc áp dụng NIST 800-63-3 Digital Identity Guidelines, đưa vào các biện pháp kiểm soát xác thực hiện đại, dựa trên bằng chứng và nâng cao. Mặc dù chúng tôi dự đoán sẽ có một số phản đối đối với việc đồng bộ với một tiêu chuẩn xác thực nâng cao, chúng tôi cho rằng các tiêu chuẩn cần được đồng bộ với nhau, nhất là khi có một tiêu chuẩn an toàn ứng dụng khác được đánh giá cao và dựa trên bằng chứng.

Các tiêu chuẩn an toàn thông tin nên cố gắng giảm thiểu số lượng yêu cầu riêng biệt, để các tổ chức tuân thủ không phải lựa chọn giữa các biện pháp kiểm soát cạnh tranh hoặc không tương thích. OWASP Top 10 2017 và nay là OWASP Application Security Verification Standard đã đồng bộ với NIST 800-63 về xác thực và quản lý phiên. Chúng tôi khuyến khích các tổ chức xây dựng tiêu chuẩn khác cùng làm việc với chúng tôi, NIST và các bên khác để đi đến một bộ biện pháp kiểm soát an toàn ứng dụng được chấp nhận rộng rãi, nhằm tối đa hóa an toàn và giảm thiểu chi phí tuân thủ.

ASVS 4.0 đã được đánh số lại hoàn toàn từ đầu đến cuối. Cách đánh số mới cho phép chúng tôi lấp các khoảng trống từ những chương đã biến mất từ lâu, và chia nhỏ các chương dài để giảm số lượng biện pháp kiểm soát mà một lập trình viên hoặc một nhóm phải tuân thủ. Ví dụ, nếu ứng dụng không dùng JWT thì toàn bộ phần về JWT trong chương quản lý phiên không áp dụng.

Điểm mới trong 4.0 là bản ánh xạ toàn diện sang Common Weakness Enumeration (CWE), một trong những yêu cầu tính năng được mong muốn nhất mà chúng tôi nhận được trong thập kỷ qua. Việc ánh xạ CWE cho phép các nhà sản xuất công cụ và những người dùng phần mềm quản lý lỗ hổng đối chiếu kết quả từ các công cụ khác và từ các phiên bản ASVS trước với 4.0 trở về sau. Để có chỗ cho cột CWE, chúng tôi phải bỏ cột "Since" (Từ phiên bản), vì khi đã đánh số lại hoàn toàn thì cột này không còn nhiều ý nghĩa như ở các phiên bản ASVS trước. Không phải hạng mục nào trong ASVS cũng có CWE tương ứng, và do CWE có rất nhiều mục trùng lặp, chúng tôi cố gắng dùng mục được sử dụng phổ biến nhất chứ không nhất thiết là mục gần nghĩa nhất. Các biện pháp kiểm soát xác minh không phải lúc nào cũng ánh xạ được sang các điểm yếu tương đương. Chúng tôi hoan nghênh việc tiếp tục thảo luận với cộng đồng CWE và với lĩnh vực an toàn thông tin nói chung để thu hẹp khoảng cách này.

Chúng tôi đã nỗ lực đáp ứng toàn diện và vượt các yêu cầu về xử lý OWASP Top 10 2017 và OWASP Proactive Controls 2018. Vì OWASP Top 10 2017 là mức tối thiểu để không bị coi là cẩu thả, chúng tôi chủ ý đặt tất cả các yêu cầu thuộc Top 10 (trừ các yêu cầu cụ thể về ghi log) ở Cấp độ 1, giúp những đơn vị đã áp dụng OWASP Top 10 dễ dàng tiến lên một tiêu chuẩn bảo mật thực thụ.

Chúng tôi đặt mục tiêu bảo đảm ASVS 4.0 Cấp độ 1 là tập hợp bao trùm toàn diện của PCI DSS 3.2.1 Mục 6.5, về thiết kế ứng dụng, lập trình, kiểm thử, rà soát mã nguồn an toàn và kiểm thử xâm nhập. Điều này đòi hỏi phải bao quát tràn bộ đệm (buffer overflow) và các thao tác bộ nhớ không an toàn trong V5, cùng các cờ biên dịch liên quan đến bộ nhớ không an toàn trong V14, bên cạnh các yêu cầu xác minh ứng dụng và dịch vụ web hàng đầu ngành vốn đã có.

Chúng tôi đã hoàn tất việc chuyển ASVS từ các biện pháp kiểm soát nguyên khối chỉ ở phía máy chủ sang cung cấp các biện pháp kiểm soát an toàn cho mọi ứng dụng và API hiện đại. Trong thời đại của lập trình hàm, API không máy chủ (server-less), di động, đám mây, container, CI/CD và DevSecOps, liên kết danh tính (federation) và nhiều thứ khác, chúng ta không thể tiếp tục bỏ qua kiến trúc ứng dụng hiện đại. Các ứng dụng hiện đại được thiết kế rất khác với những ứng dụng được xây dựng khi ASVS gốc ra đời năm 2009. ASVS luôn phải nhìn xa về tương lai để đưa ra lời khuyên đúng đắn cho đối tượng chính của chúng tôi là các lập trình viên. Chúng tôi đã làm rõ hoặc loại bỏ mọi yêu cầu giả định rằng ứng dụng chạy trên các hệ thống thuộc sở hữu của một tổ chức duy nhất.

Do quy mô của ASVS 4.0, cũng như mong muốn trở thành ASVS nền tảng cho mọi nỗ lực ASVS khác, chúng tôi đã loại bỏ chương về di động, nhường cho Mobile Application Security Verification Standard (MASVS). Phụ lục về Internet of Things sẽ xuất hiện trong một IoT ASVS trong tương lai do OWASP Internet of Things Project đảm nhiệm. Chúng tôi đã đưa vào bản xem trước sớm của IoT ASVS ở Phụ lục C. Chúng tôi cảm ơn cả nhóm OWASP Mobile và nhóm OWASP IoT Project đã hỗ trợ ASVS, và mong được làm việc với họ trong tương lai để cung cấp các tiêu chuẩn bổ trợ.

Cuối cùng, chúng tôi đã loại bỏ trùng lặp và bỏ các biện pháp kiểm soát ít tác động hơn. Theo thời gian, ASVS trở thành một bộ biện pháp kiểm soát toàn diện, nhưng không phải biện pháp nào cũng có hiệu quả như nhau trong việc tạo ra phần mềm an toàn. Nỗ lực loại bỏ các hạng mục tác động thấp này còn có thể đi xa hơn. Trong một phiên bản ASVS tương lai, Common Weakness Scoring System (CWSS) sẽ giúp ưu tiên hơn nữa những biện pháp kiểm soát thực sự quan trọng và những biện pháp nên loại bỏ.

Từ phiên bản 4.0, ASVS sẽ chỉ tập trung trở thành tiêu chuẩn hàng đầu cho ứng dụng và dịch vụ web, bao quát cả kiến trúc ứng dụng truyền thống và hiện đại, cùng các thực hành bảo mật agile và văn hóa DevSecOps.

---

<a id="phan-4"></a>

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

---

<a id="phan-5"></a>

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

---

<a id="phan-6"></a>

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

---

<a id="phan-7"></a>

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

---

<a id="phan-8"></a>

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

---

<a id="phan-9"></a>

# V4 Kiểm soát truy cập

## Mục tiêu kiểm soát

Phân quyền là khái niệm chỉ cho phép những người được cấp quyền truy cập vào tài nguyên. Đảm bảo rằng một ứng dụng đã được xác minh đáp ứng các yêu cầu cấp cao sau:

* Những người truy cập tài nguyên có thông tin xác thực hợp lệ để làm điều đó.
* Người dùng được gắn với một tập vai trò và đặc quyền được xác định rõ ràng.
* Siêu dữ liệu về vai trò và quyền hạn được bảo vệ khỏi bị phát lại hoặc giả mạo.

## Yêu cầu xác minh bảo mật

## V4.1 Thiết kế kiểm soát truy cập chung

| # | Mô tả | L1 | L2 | L3 | CWE |
| :---: | :--- | :---: | :---:| :---: | :---: |
| **4.1.1** | Xác minh rằng ứng dụng thực thi các quy tắc kiểm soát truy cập trên một tầng dịch vụ đáng tin cậy, đặc biệt khi có kiểm soát truy cập phía máy khách mà có thể bị vượt qua. | ✓ | ✓ | ✓ | 602 |
| **4.1.2** | Xác minh rằng mọi thuộc tính của người dùng và dữ liệu cũng như thông tin chính sách được các kiểm soát truy cập sử dụng không thể bị người dùng cuối thao túng trừ khi được cho phép cụ thể. | ✓ | ✓ | ✓ | 639 |
| **4.1.3** | Xác minh rằng nguyên tắc đặc quyền tối thiểu được áp dụng - người dùng chỉ được truy cập các chức năng, tệp dữ liệu, URL, controller, dịch vụ và các tài nguyên khác mà họ có quyền cụ thể. Điều này bao hàm việc bảo vệ chống giả mạo và leo thang đặc quyền. ([C7](https://owasp.org/www-project-proactive-controls/#div-numbering)) | ✓ | ✓ | ✓ | 285 |
| **4.1.4** | [ĐÃ XÓA, TRÙNG VỚI 4.1.3] | | | | |
| **4.1.5** | Xác minh rằng các kiểm soát truy cập thất bại một cách an toàn, kể cả khi xảy ra ngoại lệ. ([C10](https://owasp.org/www-project-proactive-controls/#div-numbering)) | ✓ | ✓ | ✓ | 285 |

## V4.2 Kiểm soát truy cập cấp thao tác

| # | Mô tả | L1 | L2 | L3 | CWE |
| :---: | :--- | :---: | :---:| :---: | :---: |
| **4.2.1** | Xác minh rằng dữ liệu và API nhạy cảm được bảo vệ chống lại các cuộc tấn công Tham chiếu đối tượng trực tiếp không an toàn (IDOR) nhắm vào việc tạo, đọc, cập nhật và xóa bản ghi, chẳng hạn như tạo hoặc cập nhật bản ghi của người khác, xem bản ghi của tất cả mọi người, hoặc xóa toàn bộ bản ghi. | ✓ | ✓ | ✓ | 639 |
| **4.2.2** | Xác minh rằng ứng dụng hoặc framework thực thi cơ chế chống CSRF mạnh để bảo vệ các chức năng đã xác thực, và cơ chế chống tự động hóa hoặc chống CSRF hiệu quả bảo vệ các chức năng chưa xác thực. | ✓ | ✓ | ✓ | 352 |

## V4.3 Các lưu ý khác về kiểm soát truy cập

| # | Mô tả | L1 | L2 | L3 | CWE |
| :---: | :--- | :---: | :---:| :---: | :---: |
| **4.3.1** | Xác minh rằng các giao diện quản trị sử dụng xác thực đa yếu tố phù hợp để ngăn chặn việc sử dụng trái phép. | ✓ | ✓ | ✓ | 419 |
| **4.3.2** | Xác minh rằng tính năng duyệt thư mục bị vô hiệu hóa trừ khi chủ ý muốn bật. Ngoài ra, ứng dụng không được cho phép phát hiện hoặc làm lộ siêu dữ liệu của tệp hoặc thư mục, chẳng hạn Thumbs.db, .DS_Store, các thư mục .git hoặc .svn. | ✓ | ✓ | ✓ | 548 |
| **4.3.3** | Xác minh rằng ứng dụng có phân quyền bổ sung (chẳng hạn xác thực tăng cường hoặc xác thực thích ứng) cho các hệ thống có giá trị thấp hơn, và / hoặc phân tách nhiệm vụ cho các ứng dụng có giá trị cao để thực thi các kiểm soát chống gian lận phù hợp với rủi ro của ứng dụng và các vụ gian lận trước đây. | | ✓ | ✓ | 732 |

## Tài liệu tham khảo

Để biết thêm thông tin, xem thêm:

* [OWASP Testing Guide 4.0: Authorization](https://owasp.org/www-project-web-security-testing-guide/v41/4-Web_Application_Security_Testing/05-Authorization_Testing/README.html)
* [OWASP Cheat Sheet: Access Control](https://cheatsheetseries.owasp.org/cheatsheets/Access_Control_Cheat_Sheet.html)
* [OWASP CSRF Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Cross-Site_Request_Forgery_Prevention_Cheat_Sheet.html)
* [OWASP REST Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/REST_Security_Cheat_Sheet.html)

---

<a id="phan-10"></a>

# V5 Xác thực đầu vào, Làm sạch và Mã hóa đầu ra

## Mục tiêu kiểm soát

Điểm yếu bảo mật phổ biến nhất của ứng dụng web là không xác thực đúng đầu vào đến từ máy khách hoặc môi trường trước khi sử dụng trực tiếp mà không mã hóa đầu ra. Điểm yếu này dẫn đến hầu hết các lỗ hổng nghiêm trọng trong ứng dụng web, chẳng hạn Cross-Site Scripting (XSS), SQL injection, interpreter injection, tấn công locale/Unicode, tấn công hệ thống tệp và tràn bộ đệm.

Đảm bảo rằng một ứng dụng đã được xác minh đáp ứng các yêu cầu cấp cao sau:

* Kiến trúc xác thực đầu vào và mã hóa đầu ra có một quy trình (pipeline) được thống nhất để ngăn chặn các cuộc tấn công injection.
* Dữ liệu đầu vào được định kiểu chặt chẽ, được xác thực, được kiểm tra phạm vi hoặc độ dài, hoặc trong trường hợp xấu nhất là được làm sạch hoặc lọc.
* Dữ liệu đầu ra được mã hóa hoặc thoát (escape) theo ngữ cảnh của dữ liệu, càng gần trình thông dịch càng tốt.

Với kiến trúc ứng dụng web hiện đại, mã hóa đầu ra quan trọng hơn bao giờ hết. Trong một số tình huống, rất khó cung cấp xác thực đầu vào vững chắc, vì vậy việc sử dụng các API an toàn hơn như truy vấn tham số hóa, framework template tự động thoát, hoặc mã hóa đầu ra được lựa chọn cẩn thận là then chốt đối với bảo mật của ứng dụng.

## V5.1 Xác thực đầu vào

Các biện pháp kiểm soát xác thực đầu vào được triển khai đúng cách, sử dụng danh sách cho phép (allow list) mang tính khẳng định và định kiểu dữ liệu chặt chẽ, có thể loại bỏ hơn 90% các cuộc tấn công injection. Kiểm tra độ dài và phạm vi có thể giảm thêm. Việc xây dựng sẵn xác thực đầu vào an toàn là bắt buộc trong giai đoạn kiến trúc ứng dụng, các sprint thiết kế, lập trình, và kiểm thử đơn vị và tích hợp. Mặc dù nhiều hạng mục trong số này không thể được tìm thấy trong kiểm thử xâm nhập, hậu quả của việc không triển khai chúng thường được tìm thấy trong V5.3 - Các yêu cầu về Mã hóa đầu ra và Ngăn chặn Injection. Lập trình viên và người rà soát mã an toàn được khuyến nghị coi phần này như thể L1 là bắt buộc đối với tất cả các hạng mục để ngăn chặn injection.

| # | Mô tả | L1 | L2 | L3 | CWE |
| :---: | :--- | :---: | :---:| :---: | :---: |
| **5.1.1** | Xác minh rằng ứng dụng có biện pháp phòng thủ chống lại các cuộc tấn công HTTP parameter pollution, đặc biệt nếu framework của ứng dụng không phân biệt nguồn của các tham số yêu cầu (GET, POST, cookie, header hoặc biến môi trường). | ✓ | ✓ | ✓ | 235 |
| **5.1.2** | Xác minh rằng các framework bảo vệ chống lại các cuộc tấn công gán tham số hàng loạt (mass parameter assignment), hoặc ứng dụng có biện pháp đối phó để bảo vệ chống lại việc gán tham số không an toàn, chẳng hạn đánh dấu các trường là private hoặc tương tự. ([C5](https://owasp.org/www-project-proactive-controls/#div-numbering)) | ✓ | ✓ | ✓ | 915 |
| **5.1.3** | Xác minh rằng mọi đầu vào (trường biểu mẫu HTML, yêu cầu REST, tham số URL, HTTP header, cookie, tệp batch, nguồn cấp RSS, v.v.) được xác thực bằng xác thực khẳng định (danh sách cho phép). ([C5](https://owasp.org/www-project-proactive-controls/#div-numbering)) | ✓ | ✓ | ✓ | 20 |
| **5.1.4** | Xác minh rằng dữ liệu có cấu trúc được định kiểu chặt chẽ và được xác thực theo một lược đồ đã định nghĩa, bao gồm ký tự cho phép, độ dài và mẫu (ví dụ số thẻ tín dụng, địa chỉ e-mail, số điện thoại, hoặc xác thực rằng hai trường liên quan là hợp lý, chẳng hạn kiểm tra quận/huyện và mã bưu chính khớp nhau). ([C5](https://owasp.org/www-project-proactive-controls/#div-numbering)) | ✓ | ✓ | ✓ | 20 |
| **5.1.5** | Xác minh rằng việc chuyển hướng (redirect) và chuyển tiếp (forward) URL chỉ cho phép các đích nằm trong danh sách cho phép, hoặc hiển thị cảnh báo khi chuyển hướng đến nội dung có thể không đáng tin cậy. | ✓ | ✓ | ✓ | 601 |

## V5.2 Làm sạch và Sandbox

| # | Mô tả | L1 | L2 | L3 | CWE |
| :---: | :--- | :---: | :---:| :---: | :---: |
| **5.2.1** | Xác minh rằng mọi đầu vào HTML không đáng tin cậy từ các trình soạn thảo WYSIWYG hoặc tương tự đều được làm sạch đúng cách bằng thư viện làm sạch HTML hoặc tính năng của framework. ([C5](https://owasp.org/www-project-proactive-controls/#div-numbering)) | ✓ | ✓ | ✓ | 116 |
| **5.2.2** | Xác minh rằng dữ liệu phi cấu trúc được làm sạch để thực thi các biện pháp an toàn như ký tự cho phép và độ dài. | ✓ | ✓ | ✓ | 138 |
| **5.2.3** | Xác minh rằng ứng dụng làm sạch đầu vào của người dùng trước khi chuyển cho các hệ thống thư để bảo vệ chống SMTP hoặc IMAP injection. | ✓ | ✓ | ✓ | 147 |
| **5.2.4** | Xác minh rằng ứng dụng tránh sử dụng eval() hoặc các tính năng thực thi mã động khác. Khi không có lựa chọn thay thế, mọi đầu vào của người dùng được đưa vào phải được làm sạch hoặc đặt trong sandbox trước khi được thực thi. | ✓ | ✓ | ✓ | 95 |
| **5.2.5** | Xác minh rằng ứng dụng bảo vệ chống các cuộc tấn công template injection bằng cách bảo đảm mọi đầu vào của người dùng được đưa vào đều được làm sạch hoặc đặt trong sandbox. | ✓ | ✓ | ✓ | 94 |
| **5.2.6** | Xác minh rằng ứng dụng bảo vệ chống các cuộc tấn công SSRF, bằng cách xác thực hoặc làm sạch dữ liệu không đáng tin cậy hoặc siêu dữ liệu tệp HTTP, chẳng hạn tên tệp và các trường nhập URL, và sử dụng danh sách cho phép các giao thức, tên miền, đường dẫn và cổng. | ✓ | ✓ | ✓ | 918 |
| **5.2.7** | Xác minh rằng ứng dụng làm sạch, vô hiệu hóa hoặc đặt trong sandbox nội dung có thể chứa script của Scalable Vector Graphics (SVG) do người dùng cung cấp, đặc biệt liên quan đến XSS phát sinh từ các script nội tuyến (inline) và foreignObject. | ✓ | ✓ | ✓ | 159 |
| **5.2.8** | Xác minh rằng ứng dụng làm sạch, vô hiệu hóa hoặc đặt trong sandbox nội dung ngôn ngữ template có thể chứa script hoặc biểu thức do người dùng cung cấp, chẳng hạn Markdown, CSS hoặc XSL stylesheet, BBCode, hoặc tương tự. | ✓ | ✓ | ✓ | 94 |

## V5.3 Mã hóa đầu ra và Ngăn chặn Injection

Mã hóa đầu ra gần hoặc kề với trình thông dịch đang sử dụng là then chốt đối với bảo mật của mọi ứng dụng. Thông thường, mã hóa đầu ra không được lưu trữ lâu dài, mà được dùng để làm cho đầu ra an toàn trong ngữ cảnh đầu ra phù hợp để sử dụng ngay. Việc không mã hóa đầu ra sẽ dẫn đến một ứng dụng không an toàn, có thể bị injection và không bảo mật.

| # | Mô tả | L1 | L2 | L3 | CWE |
| :---: | :--- | :---: | :---:| :---: | :---: |
| **5.3.1** | Xác minh rằng mã hóa đầu ra phù hợp với trình thông dịch và ngữ cảnh yêu cầu. Ví dụ, sử dụng các bộ mã hóa dành riêng cho giá trị HTML, thuộc tính HTML, JavaScript, tham số URL, HTTP header, SMTP và các loại khác tùy theo ngữ cảnh, đặc biệt đối với đầu vào không đáng tin cậy (ví dụ tên chứa Unicode hoặc dấu nháy đơn, chẳng hạn ねこ hoặc O'Hara). ([C4](https://owasp.org/www-project-proactive-controls/#div-numbering)) | ✓ | ✓ | ✓ | 116 |
| **5.3.2** | Xác minh rằng mã hóa đầu ra giữ nguyên bộ ký tự và locale do người dùng chọn, sao cho mọi điểm mã Unicode đều hợp lệ và được xử lý an toàn. ([C4](https://owasp.org/www-project-proactive-controls/#div-numbering)) | ✓ | ✓ | ✓ | 176 |
| **5.3.3** | Xác minh rằng việc thoát đầu ra theo ngữ cảnh, tốt nhất là tự động - hoặc trong trường hợp xấu nhất là thủ công - bảo vệ chống XSS dạng reflected, stored và DOM-based. ([C4](https://owasp.org/www-project-proactive-controls/#div-numbering)) | ✓ | ✓ | ✓ | 79 |
| **5.3.4** | Xác minh rằng việc chọn dữ liệu hoặc các truy vấn cơ sở dữ liệu (ví dụ SQL, HQL, ORM, NoSQL) sử dụng truy vấn tham số hóa, ORM, entity framework, hoặc được bảo vệ theo cách khác khỏi các cuộc tấn công database injection. ([C3](https://owasp.org/www-project-proactive-controls/#div-numbering)) | ✓ | ✓ | ✓ | 89 |
| **5.3.5** | Xác minh rằng khi không có cơ chế tham số hóa hoặc an toàn hơn, mã hóa đầu ra theo ngữ cảnh cụ thể được sử dụng để bảo vệ chống các cuộc tấn công injection, chẳng hạn dùng SQL escaping để bảo vệ chống SQL injection. ([C3, C4](https://owasp.org/www-project-proactive-controls/#div-numbering)) | ✓ | ✓ | ✓ | 89 |
| **5.3.6** | Xác minh rằng ứng dụng bảo vệ chống các cuộc tấn công JSON injection, JSON eval và đánh giá biểu thức JavaScript. ([C4](https://owasp.org/www-project-proactive-controls/#div-numbering)) | ✓ | ✓ | ✓ | 830 |
| **5.3.7** | Xác minh rằng ứng dụng bảo vệ chống các lỗ hổng LDAP injection, hoặc đã triển khai các biện pháp kiểm soát bảo mật cụ thể để ngăn chặn LDAP injection. ([C4](https://owasp.org/www-project-proactive-controls/#div-numbering)) | ✓ | ✓ | ✓ | 90 |
| **5.3.8** | Xác minh rằng ứng dụng bảo vệ chống OS command injection và các lệnh gọi hệ điều hành sử dụng truy vấn HĐH tham số hóa hoặc sử dụng mã hóa đầu ra dòng lệnh theo ngữ cảnh. ([C4](https://owasp.org/www-project-proactive-controls/#div-numbering)) | ✓ | ✓ | ✓ | 78 |
| **5.3.9** | Xác minh rằng ứng dụng bảo vệ chống các cuộc tấn công Local File Inclusion (LFI) hoặc Remote File Inclusion (RFI). | ✓ | ✓ | ✓ | 829 |
| **5.3.10** | Xác minh rằng ứng dụng bảo vệ chống các cuộc tấn công XPath injection hoặc XML injection. ([C4](https://owasp.org/www-project-proactive-controls/#div-numbering)) | ✓ | ✓ | ✓ | 643 |

Lưu ý: Sử dụng truy vấn tham số hóa hoặc thoát SQL không phải lúc nào cũng đủ; tên bảng và tên cột, ORDER BY, v.v. không thể được thoát. Việc đưa dữ liệu do người dùng cung cấp đã được thoát vào các vị trí này dẫn đến truy vấn thất bại hoặc SQL injection.

Lưu ý: Định dạng SVG cho phép rõ ràng script ECMA trong hầu hết mọi ngữ cảnh, vì vậy có thể không thể chặn hoàn toàn mọi vector XSS qua SVG. Nếu bắt buộc phải cho tải lên SVG, chúng tôi đặc biệt khuyến nghị phục vụ các tệp được tải lên này dưới dạng text/plain hoặc sử dụng một tên miền nội dung do người dùng cung cấp riêng biệt để ngăn XSS thành công chiếm quyền kiểm soát ứng dụng.

## V5.4 Bộ nhớ, Chuỗi và Mã không được quản lý

Các yêu cầu sau chỉ áp dụng khi ứng dụng sử dụng ngôn ngữ lập trình hệ thống hoặc mã không được quản lý (unmanaged code).

| # | Mô tả | L1 | L2 | L3 | CWE |
| :---: | :--- | :---: | :---:| :---: | :---: |
| **5.4.1** | Xác minh rằng ứng dụng sử dụng chuỗi an toàn bộ nhớ, sao chép bộ nhớ an toàn hơn và phép toán con trỏ an toàn để phát hiện hoặc ngăn chặn tràn stack, buffer hoặc heap. | | ✓ | ✓ | 120 |
| **5.4.2** | Xác minh rằng chuỗi định dạng (format string) không nhận đầu vào có khả năng độc hại, và là hằng số. | | ✓ | ✓ | 134 |
| **5.4.3** | Xác minh rằng các kỹ thuật kiểm tra dấu, phạm vi và xác thực đầu vào được sử dụng để ngăn tràn số nguyên. | | ✓ | ✓ | 190 |

## V5.5 Ngăn chặn Deserialization

| # | Mô tả | L1 | L2 | L3 | CWE |
| :---: | :--- | :---: | :---:| :---: | :---: |
| **5.5.1** | Xác minh rằng các đối tượng được tuần tự hóa (serialized) sử dụng kiểm tra tính toàn vẹn hoặc được mã hóa để ngăn việc tạo đối tượng độc hại hoặc giả mạo dữ liệu. ([C5](https://owasp.org/www-project-proactive-controls/#div-numbering)) | ✓ | ✓ | ✓ | 502 |
| **5.5.2** | Xác minh rằng ứng dụng giới hạn đúng cách các trình phân tích cú pháp XML chỉ dùng cấu hình hạn chế nhất có thể và bảo đảm các tính năng không an toàn như phân giải thực thể bên ngoài bị vô hiệu hóa để ngăn các cuộc tấn công XML eXternal Entity (XXE). | ✓ | ✓ | ✓ | 611 |
| **5.5.3** | Xác minh rằng việc giải tuần tự hóa (deserialization) dữ liệu không đáng tin cậy được tránh hoặc được bảo vệ, cả trong mã tùy chỉnh lẫn thư viện bên thứ ba (chẳng hạn các trình phân tích JSON, XML và YAML). | ✓ | ✓ | ✓ | 502 |
| **5.5.4** | Xác minh rằng khi phân tích JSON trong trình duyệt hoặc backend dựa trên JavaScript, JSON.parse được sử dụng để phân tích tài liệu JSON. Không dùng eval() để phân tích JSON. | ✓ | ✓ | ✓ | 95 |

## Tài liệu tham khảo

Để biết thêm thông tin, xem thêm:

* [OWASP Testing Guide 4.0: Input Validation Testing](https://owasp.org/www-project-web-security-testing-guide/v41/4-Web_Application_Security_Testing/07-Input_Validation_Testing/README.html)
* [OWASP Cheat Sheet: Input Validation](https://cheatsheetseries.owasp.org/cheatsheets/Input_Validation_Cheat_Sheet.html)
* [OWASP Testing Guide 4.0: Testing for HTTP Parameter Pollution](https://owasp.org/www-project-web-security-testing-guide/v41/4-Web_Application_Security_Testing/07-Input_Validation_Testing/04-Testing_for_HTTP_Parameter_Pollution.html)
* [OWASP LDAP Injection Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/LDAP_Injection_Prevention_Cheat_Sheet.html)
* [OWASP Testing Guide 4.0: Client Side Testing](https://owasp.org/www-project-web-security-testing-guide/latest/4-Web_Application_Security_Testing/11-Client_Side_Testing/)
* [OWASP Cross Site Scripting Prevention Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Cross_Site_Scripting_Prevention_Cheat_Sheet.html)
* [OWASP DOM Based Cross Site Scripting Prevention Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/DOM_based_XSS_Prevention_Cheat_Sheet.html)
* [OWASP Java Encoding Project](https://owasp.org/owasp-java-encoder/)
* [OWASP Mass Assignment Prevention Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Mass_Assignment_Cheat_Sheet.html)
* [DOMPurify - Client-side HTML Sanitization Library](https://github.com/cure53/DOMPurify)
* [XML External Entity (XXE) Prevention Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/XML_External_Entity_Prevention_Cheat_Sheet.html)

Để biết thêm thông tin về tự động thoát (auto-escaping), xem:

* [Reducing XSS by way of Automatic Context-Aware Escaping in Template Systems](https://googleonlinesecurity.blogspot.com/2009/03/reducing-xss-by-way-of-automatic.html)
* [AngularJS Strict Contextual Escaping](https://docs.angularjs.org/api/ng/service/$sce)
* [AngularJS ngBind](https://docs.angularjs.org/api/ng/directive/ngBind)
* [Angular Sanitization](https://angular.io/guide/security#sanitization-and-security-contexts)
* [Angular Security](https://angular.io/guide/security)
* [ReactJS Escaping](https://reactjs.org/docs/introducing-jsx.html#jsx-prevents-injection-attacks)
* [Improperly Controlled Modification of Dynamically-Determined Object Attributes](https://cwe.mitre.org/data/definitions/915.html)

Để biết thêm thông tin về deserialization, xem:

* [OWASP Deserialization Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Deserialization_Cheat_Sheet.html)
* [OWASP Deserialization of Untrusted Data Guide](https://owasp.org/www-community/vulnerabilities/Deserialization_of_untrusted_data)

---

<a id="phan-11"></a>

# V6 Mật mã lưu trữ

## Mục tiêu kiểm soát

Đảm bảo rằng một ứng dụng đã được xác minh đáp ứng các yêu cầu cấp cao sau:

* Tất cả các mô-đun mật mã thất bại theo cách an toàn và các lỗi được xử lý đúng cách.
* Sử dụng bộ tạo số ngẫu nhiên phù hợp.
* Quyền truy cập vào các khóa được quản lý an toàn.

## V6.1 Phân loại dữ liệu

Tài sản quan trọng nhất là dữ liệu được ứng dụng xử lý, lưu trữ hoặc truyền tải. Luôn thực hiện đánh giá tác động quyền riêng tư để phân loại đúng nhu cầu bảo vệ dữ liệu của mọi dữ liệu được lưu trữ.

| # | Mô tả | L1 | L2 | L3 | CWE |
| :---: | :--- | :---: | :---:| :---: | :---: |
| **6.1.1** | Xác minh rằng dữ liệu riêng tư chịu sự điều chỉnh được lưu trữ ở dạng mã hóa khi ở trạng thái nghỉ (at rest), chẳng hạn Thông tin nhận dạng cá nhân (PII), thông tin cá nhân nhạy cảm, hoặc dữ liệu được đánh giá là có khả năng thuộc phạm vi điều chỉnh của GDPR của EU. | | ✓ | ✓ | 311 |
| **6.1.2** | Xác minh rằng dữ liệu sức khỏe chịu sự điều chỉnh được lưu trữ ở dạng mã hóa khi ở trạng thái nghỉ, chẳng hạn hồ sơ y tế, chi tiết thiết bị y tế, hoặc hồ sơ nghiên cứu đã bị giải ẩn danh. | | ✓ | ✓ | 311 |
| **6.1.3** | Xác minh rằng dữ liệu tài chính chịu sự điều chỉnh được lưu trữ ở dạng mã hóa khi ở trạng thái nghỉ, chẳng hạn tài khoản tài chính, các khoản vỡ nợ hoặc lịch sử tín dụng, hồ sơ thuế, lịch sử trả lương, người thụ hưởng, hoặc hồ sơ thị trường hay nghiên cứu đã bị giải ẩn danh. | | ✓ | ✓ | 311 |

## V6.2 Thuật toán

Những tiến bộ gần đây trong mật mã học có nghĩa là các thuật toán và độ dài khóa trước đây an toàn nay không còn an toàn hoặc đủ để bảo vệ dữ liệu. Do đó, phải có khả năng thay đổi thuật toán.

Mặc dù phần này không dễ kiểm thử xâm nhập, lập trình viên nên coi toàn bộ phần này là bắt buộc dù L1 không có ở hầu hết các hạng mục.

| # | Mô tả | L1 | L2 | L3 | CWE |
| :---: | :--- | :---: | :---:| :---: | :---: |
| **6.2.1** | Xác minh rằng tất cả các mô-đun mật mã thất bại một cách an toàn, và các lỗi được xử lý theo cách không cho phép các cuộc tấn công Padding Oracle. | ✓ | ✓ | ✓ | 310 |
| **6.2.2** | Xác minh rằng sử dụng các thuật toán, chế độ và thư viện mật mã đã được ngành kiểm chứng hoặc được chính phủ phê duyệt, thay vì mật mã tự viết. ([C8](https://owasp.org/www-project-proactive-controls/#div-numbering)) | | ✓ | ✓ | 327 |
| **6.2.3** | Xác minh rằng vectơ khởi tạo mã hóa, cấu hình mã (cipher) và các chế độ khối được cấu hình an toàn theo khuyến nghị mới nhất. | | ✓ | ✓ | 326 |
| **6.2.4** | Xác minh rằng các thuật toán số ngẫu nhiên, mã hóa hoặc băm, độ dài khóa, số vòng, mã (cipher) hoặc chế độ có thể được cấu hình lại, nâng cấp hoặc thay thế bất kỳ lúc nào, để bảo vệ chống lại các sự cố phá vỡ mật mã. ([C8](https://owasp.org/www-project-proactive-controls/#div-numbering)) | | ✓ | ✓ | 326 |
| **6.2.5** | Xác minh rằng không sử dụng các chế độ khối đã biết là không an toàn (ví dụ ECB, v.v.), các chế độ đệm (padding) (ví dụ PKCS#1 v1.5, v.v.), các mã có kích thước khối nhỏ (ví dụ Triple-DES, Blowfish, v.v.) và các thuật toán băm yếu (ví dụ MD5, SHA1, v.v.), trừ khi cần để tương thích ngược. | | ✓ | ✓ | 326 |
| **6.2.6** | Xác minh rằng nonce, vectơ khởi tạo và các số dùng một lần khác không được sử dụng quá một lần với một khóa mã hóa nhất định. Phương pháp sinh phải phù hợp với thuật toán đang dùng. | | ✓ | ✓ | 326 |
| **6.2.7** | Xác minh rằng dữ liệu được mã hóa được xác thực thông qua chữ ký, các chế độ mã có xác thực (authenticated cipher mode) hoặc HMAC để bảo đảm bản mã không bị bên không được phép thay đổi. | | | ✓ | 326 |
| **6.2.8** | Xác minh rằng tất cả các phép toán mật mã có thời gian không đổi (constant-time), không có các phép toán 'đoản mạch' (short-circuit) trong so sánh, tính toán hoặc giá trị trả về, để tránh rò rỉ thông tin. | | | ✓ | 385 |

## V6.3 Giá trị ngẫu nhiên

Việc sinh số giả ngẫu nhiên (PRNG) thực sự đúng cách là cực kỳ khó. Nhìn chung, các nguồn entropy tốt trong một hệ thống sẽ nhanh chóng cạn kiệt nếu bị dùng quá mức, nhưng các nguồn có độ ngẫu nhiên thấp hơn có thể dẫn đến khóa và bí mật có thể đoán trước được.

| # | Mô tả | L1 | L2 | L3 | CWE |
| :---: | :--- | :---: | :---:| :---: | :---: |
| **6.3.1** | Xác minh rằng tất cả số ngẫu nhiên, tên tệp ngẫu nhiên, GUID ngẫu nhiên và chuỗi ngẫu nhiên được sinh bằng bộ sinh số ngẫu nhiên an toàn về mật mã đã được phê duyệt của mô-đun mật mã, khi các giá trị ngẫu nhiên này nhằm mục đích không thể bị kẻ tấn công đoán ra. | | ✓ | ✓ | 338 |
| **6.3.2** | Xác minh rằng các GUID ngẫu nhiên được tạo bằng thuật toán GUID v4 và một Bộ sinh số giả ngẫu nhiên an toàn về mật mã (CSPRNG). Các GUID được tạo bằng bộ sinh số giả ngẫu nhiên khác có thể đoán trước được. | | ✓ | ✓ | 338 |
| **6.3.3** | Xác minh rằng các số ngẫu nhiên được tạo với entropy phù hợp ngay cả khi ứng dụng chịu tải nặng, hoặc ứng dụng suy giảm một cách có kiểm soát trong những trường hợp như vậy. | | | ✓ | 338 |

## V6.4 Quản lý bí mật

Mặc dù phần này không dễ kiểm thử xâm nhập, lập trình viên nên coi toàn bộ phần này là bắt buộc dù L1 không có ở hầu hết các hạng mục.

| # | Mô tả | L1 | L2 | L3 | CWE |
| :---: | :--- | :---: | :---:| :---: | :---: |
| **6.4.1** | Xác minh rằng một giải pháp quản lý bí mật như key vault được sử dụng để tạo, lưu trữ, kiểm soát truy cập và hủy bí mật một cách an toàn. ([C8](https://owasp.org/www-project-proactive-controls/#div-numbering)) | | ✓ | ✓ | 798 |
| **6.4.2** | Xác minh rằng vật liệu khóa không bị lộ ra cho ứng dụng mà thay vào đó sử dụng một mô-đun bảo mật cô lập như vault cho các phép toán mật mã. ([C8](https://owasp.org/www-project-proactive-controls/#div-numbering)) | | ✓ | ✓ | 320 |

## Tài liệu tham khảo

Để biết thêm thông tin, xem thêm:

* [OWASP Testing Guide 4.0: Testing for weak Cryptography](https://owasp.org/www-project-web-security-testing-guide/v41/4-Web_Application_Security_Testing/09-Testing_for_Weak_Cryptography/README.html)
* [OWASP Cheat Sheet: Cryptographic Storage](https://cheatsheetseries.owasp.org/cheatsheets/Cryptographic_Storage_Cheat_Sheet.html)
* [FIPS 140-2](https://csrc.nist.gov/publications/detail/fips/140/2/final)

---

<a id="phan-12"></a>

# V7 Xử lý lỗi và Ghi nhật ký

## Mục tiêu kiểm soát

Mục tiêu chính của xử lý lỗi và ghi nhật ký là cung cấp thông tin hữu ích cho người dùng, quản trị viên và các đội ứng phó sự cố. Mục tiêu không phải là tạo ra lượng nhật ký khổng lồ, mà là nhật ký chất lượng cao, với nhiều tín hiệu hơn là nhiễu bị loại bỏ.

Nhật ký chất lượng cao thường chứa dữ liệu nhạy cảm, và phải được bảo vệ theo các luật hoặc chỉ thị về quyền riêng tư dữ liệu của địa phương. Điều này nên bao gồm:

* Không thu thập hoặc ghi nhật ký thông tin nhạy cảm trừ khi có yêu cầu cụ thể.
* Bảo đảm mọi thông tin được ghi nhật ký được xử lý an toàn và được bảo vệ theo phân loại dữ liệu của nó.
* Bảo đảm nhật ký không được lưu trữ vĩnh viễn, mà có thời hạn tồn tại tuyệt đối càng ngắn càng tốt.

Nếu nhật ký chứa dữ liệu riêng tư hoặc nhạy cảm, mà định nghĩa của chúng khác nhau giữa các quốc gia, thì nhật ký trở thành một trong những thông tin nhạy cảm nhất mà ứng dụng nắm giữ và do đó tự bản thân rất hấp dẫn đối với kẻ tấn công.

Cũng quan trọng là bảo đảm ứng dụng thất bại một cách an toàn và các lỗi không tiết lộ thông tin không cần thiết.

## V7.1 Nội dung nhật ký

Ghi nhật ký thông tin nhạy cảm là nguy hiểm - bản thân nhật ký trở thành thông tin được phân loại, nghĩa là chúng cần được mã hóa, chịu các chính sách lưu giữ, và phải được tiết lộ trong các cuộc kiểm toán bảo mật. Hãy bảo đảm chỉ lưu thông tin cần thiết trong nhật ký, và chắc chắn không có thông tin thanh toán, thông tin xác thực (bao gồm session token), thông tin nhạy cảm hoặc thông tin nhận dạng cá nhân.

V7.1 bao quát OWASP Top 10 2017:A10. Vì 2017:A10 và phần này không thể kiểm thử xâm nhập, điều quan trọng là:

* Lập trình viên phải bảo đảm tuân thủ đầy đủ phần này, như thể tất cả các hạng mục đều được đánh dấu L1
* Người kiểm thử xâm nhập phải xác nhận việc tuân thủ đầy đủ tất cả các hạng mục trong V7.1 thông qua phỏng vấn, ảnh chụp màn hình hoặc xác nhận bằng lời

| # | Mô tả | L1 | L2 | L3 | CWE |
| :---: | :--- | :---: | :---:| :---: | :---: |
| **7.1.1** | Xác minh rằng ứng dụng không ghi nhật ký thông tin xác thực hoặc chi tiết thanh toán. Session token chỉ nên được lưu trong nhật ký ở dạng băm không thể đảo ngược. ([C9, C10](https://owasp.org/www-project-proactive-controls/#div-numbering)) | ✓ | ✓ | ✓ | 532 |
| **7.1.2** | Xác minh rằng ứng dụng không ghi nhật ký các dữ liệu nhạy cảm khác được định nghĩa theo luật quyền riêng tư của địa phương hoặc chính sách bảo mật liên quan. ([C9](https://owasp.org/www-project-proactive-controls/#div-numbering)) | ✓ | ✓ | ✓ | 532 |
| **7.1.3** | Xác minh rằng ứng dụng ghi nhật ký các sự kiện liên quan đến bảo mật, bao gồm các sự kiện xác thực thành công và thất bại, các lỗi kiểm soát truy cập, các lỗi deserialization và các lỗi xác thực đầu vào. ([C5, C7](https://owasp.org/www-project-proactive-controls/#div-numbering)) | | ✓ | ✓ | 778 |
| **7.1.4** | Xác minh rằng mỗi sự kiện nhật ký bao gồm thông tin cần thiết cho phép điều tra chi tiết dòng thời gian khi một sự kiện xảy ra. ([C9](https://owasp.org/www-project-proactive-controls/#div-numbering)) | | ✓ | ✓ | 778 |

## V7.2 Xử lý nhật ký

Việc ghi nhật ký kịp thời là then chốt đối với các sự kiện kiểm toán, phân loại (triage) và leo thang. Bảo đảm nhật ký của ứng dụng rõ ràng và có thể dễ dàng được giám sát và phân tích, tại chỗ hoặc được chuyển (ship) đến một hệ thống giám sát từ xa.

V7.2 bao quát OWASP Top 10 2017:A10. Vì 2017:A10 và phần này không thể kiểm thử xâm nhập, điều quan trọng là:

* Lập trình viên phải bảo đảm tuân thủ đầy đủ phần này, như thể tất cả các hạng mục đều được đánh dấu L1
* Người kiểm thử xâm nhập phải xác nhận việc tuân thủ đầy đủ tất cả các hạng mục trong V7.2 thông qua phỏng vấn, ảnh chụp màn hình hoặc xác nhận bằng lời

| # | Mô tả | L1 | L2 | L3 | CWE |
| :---: | :--- | :---: | :---:| :---: | :---: |
| **7.2.1** | Xác minh rằng mọi quyết định xác thực đều được ghi nhật ký, mà không lưu session token hoặc mật khẩu nhạy cảm. Điều này nên bao gồm các yêu cầu cùng siêu dữ liệu liên quan cần cho các cuộc điều tra bảo mật. | | ✓ | ✓ | 778 |
| **7.2.2** | Xác minh rằng mọi quyết định kiểm soát truy cập có thể được ghi nhật ký và mọi quyết định thất bại đều được ghi nhật ký. Điều này nên bao gồm các yêu cầu cùng siêu dữ liệu liên quan cần cho các cuộc điều tra bảo mật. | | ✓ | ✓ | 285 |

## V7.3 Bảo vệ nhật ký

Nhật ký có thể bị sửa đổi hoặc xóa một cách dễ dàng thì vô dụng đối với điều tra và truy tố. Việc tiết lộ nhật ký có thể làm lộ các chi tiết bên trong của ứng dụng hoặc dữ liệu mà nó chứa. Phải cẩn trọng khi bảo vệ nhật ký khỏi việc bị tiết lộ, sửa đổi hoặc xóa trái phép.

| # | Mô tả | L1 | L2 | L3 | CWE |
| :---: | :--- | :---: | :---:| :---: | :---: |
| **7.3.1** | Xác minh rằng tất cả các thành phần ghi nhật ký mã hóa dữ liệu phù hợp để ngăn log injection. ([C9](https://owasp.org/www-project-proactive-controls/#div-numbering)) | | ✓ | ✓ | 117 |
| **7.3.2** | [ĐÃ XÓA, TRÙNG VỚI 7.3.1] | | | | |
| **7.3.3** | Xác minh rằng nhật ký bảo mật được bảo vệ khỏi truy cập và sửa đổi trái phép. ([C9](https://owasp.org/www-project-proactive-controls/#div-numbering)) | | ✓ | ✓ | 200 |
| **7.3.4** | Xác minh rằng các nguồn thời gian được đồng bộ về đúng thời gian và múi giờ. Hãy cân nhắc nghiêm túc việc chỉ ghi nhật ký theo UTC nếu các hệ thống mang tính toàn cầu để hỗ trợ phân tích pháp y sau sự cố. ([C9](https://owasp.org/www-project-proactive-controls/#div-numbering)) | | ✓ | ✓ | |

Lưu ý: Mã hóa nhật ký (7.3.1) khó kiểm thử và rà soát bằng các công cụ động tự động và kiểm thử xâm nhập, nhưng kiến trúc sư, lập trình viên và người rà soát mã nguồn nên coi đây là yêu cầu L1.

## V7.4 Xử lý lỗi

Mục đích của xử lý lỗi là cho phép ứng dụng cung cấp các sự kiện liên quan đến bảo mật để giám sát, phân loại (triage) và leo thang. Mục đích không phải là tạo ra nhật ký. Khi ghi nhật ký các sự kiện liên quan đến bảo mật, hãy bảo đảm nhật ký có mục đích, và có thể được SIEM hoặc phần mềm phân tích phân biệt.

| # | Mô tả | L1 | L2 | L3 | CWE |
| :---: | :--- | :---: | :---:| :---: | :---: |
| **7.4.1** | Xác minh rằng một thông báo chung chung được hiển thị khi xảy ra lỗi bất ngờ hoặc lỗi nhạy cảm về bảo mật, có thể kèm một ID duy nhất mà nhân viên hỗ trợ có thể dùng để điều tra. ([C10](https://owasp.org/www-project-proactive-controls/#div-numbering)) | ✓ | ✓ | ✓ | 210 |
| **7.4.2** | Xác minh rằng xử lý ngoại lệ (hoặc cơ chế tương đương về chức năng) được sử dụng xuyên suốt codebase để xử lý các điều kiện lỗi dự kiến và bất ngờ. ([C10](https://owasp.org/www-project-proactive-controls/#div-numbering)) | | ✓ | ✓ | 544 |
| **7.4.3** | Xác minh rằng một trình xử lý lỗi "phương án cuối cùng" được định nghĩa để bắt tất cả các ngoại lệ không được xử lý. ([C10](https://owasp.org/www-project-proactive-controls/#div-numbering)) | | ✓ | ✓ | 431 |

Lưu ý: Một số ngôn ngữ, chẳng hạn Swift và Go - và qua thực hành thiết kế phổ biến - nhiều ngôn ngữ hàm, không hỗ trợ ngoại lệ hoặc trình xử lý sự kiện phương án cuối cùng. Trong trường hợp này, kiến trúc sư và lập trình viên nên sử dụng một mẫu, ngôn ngữ hoặc framework phù hợp để bảo đảm ứng dụng có thể xử lý an toàn các sự kiện ngoại lệ, bất ngờ hoặc liên quan đến bảo mật.

## Tài liệu tham khảo

Để biết thêm thông tin, xem thêm:

* [OWASP Testing Guide 4.0 content: Testing for Error Handling](https://owasp.org/www-project-web-security-testing-guide/v41/4-Web_Application_Security_Testing/08-Testing_for_Error_Handling/README.html)
* [OWASP Authentication Cheat Sheet section about error messages](https://cheatsheetseries.owasp.org/cheatsheets/Authentication_Cheat_Sheet.html#authentication-and-error-messages)

---

<a id="phan-13"></a>

# V8 Bảo vệ dữ liệu

## Mục tiêu kiểm soát

Bảo vệ dữ liệu hợp lý dựa trên ba yếu tố then chốt: Tính bí mật (Confidentiality), Tính toàn vẹn (Integrity) và Tính sẵn sàng (Availability), gọi tắt là CIA. Tiêu chuẩn này giả định rằng việc bảo vệ dữ liệu được thực thi trên một hệ thống tin cậy, chẳng hạn máy chủ, đã được củng cố (hardening) và có đủ các biện pháp bảo vệ.

Ứng dụng phải giả định rằng mọi thiết bị của người dùng đều đã bị xâm phạm theo một cách nào đó. Khi ứng dụng truyền hoặc lưu trữ thông tin nhạy cảm trên các thiết bị không an toàn, chẳng hạn máy tính dùng chung, điện thoại và máy tính bảng, ứng dụng có trách nhiệm bảo đảm dữ liệu lưu trên các thiết bị đó được mã hóa và không thể bị lấy, thay đổi hoặc tiết lộ trái phép một cách dễ dàng.

Bảo đảm rằng một ứng dụng được xác minh đáp ứng các yêu cầu bảo vệ dữ liệu cấp cao sau:

* Tính bí mật: Dữ liệu phải được bảo vệ khỏi việc bị quan sát hoặc tiết lộ trái phép, cả khi truyền tải và khi lưu trữ.
* Tính toàn vẹn: Dữ liệu phải được bảo vệ khỏi việc bị kẻ tấn công trái phép tạo, thay đổi hoặc xóa với mục đích xấu.
* Tính sẵn sàng: Dữ liệu phải sẵn sàng cho người dùng được ủy quyền khi cần.

## V8.1 Bảo vệ dữ liệu chung

| # | Mô tả | L1 | L2 | L3 | CWE |
| :---: | :--- | :---: | :---:| :---: | :---: |
| **8.1.1** | Xác minh ứng dụng bảo vệ dữ liệu nhạy cảm không bị lưu đệm (cache) trong các thành phần phía máy chủ như bộ cân bằng tải và bộ nhớ đệm của ứng dụng. | | ✓ | ✓ | 524 |
| **8.1.2** | Xác minh mọi bản sao được lưu đệm hoặc tạm thời của dữ liệu nhạy cảm lưu trên máy chủ đều được bảo vệ khỏi truy cập trái phép hoặc được xóa/vô hiệu hóa sau khi người dùng được ủy quyền đã truy cập dữ liệu nhạy cảm đó. | | ✓ | ✓ | 524 |
| **8.1.3** | Xác minh ứng dụng giảm thiểu số lượng tham số trong một yêu cầu, chẳng hạn trường ẩn, biến Ajax, cookie và giá trị header. | | ✓ | ✓ | 233 |
| **8.1.4** | Xác minh ứng dụng có thể phát hiện và cảnh báo về số lượng yêu cầu bất thường, chẳng hạn theo IP, theo người dùng, tổng số mỗi giờ hoặc mỗi ngày, hoặc bất kỳ tiêu chí nào phù hợp với ứng dụng. | | ✓ | ✓ | 770 |
| **8.1.5** | Xác minh việc sao lưu định kỳ dữ liệu quan trọng được thực hiện và việc khôi phục dữ liệu thử nghiệm được tiến hành. | | | ✓ | 19 |
| **8.1.6** | Xác minh các bản sao lưu được lưu trữ an toàn để ngăn dữ liệu bị đánh cắp hoặc bị hỏng. | | | ✓ | 19 |

## V8.2 Bảo vệ dữ liệu phía máy khách

| # | Mô tả | L1 | L2 | L3 | CWE |
| :---: | :--- | :---: | :---:| :---: | :---: |
| **8.2.1** | Xác minh ứng dụng thiết lập đủ các header chống lưu đệm (anti-caching) để dữ liệu nhạy cảm không bị lưu đệm trong các trình duyệt hiện đại. | ✓ | ✓ | ✓ | 525 |
| **8.2.2** | Xác minh dữ liệu lưu trong bộ nhớ trình duyệt (chẳng hạn localStorage, sessionStorage, IndexedDB hoặc cookie) không chứa dữ liệu nhạy cảm. | ✓ | ✓ | ✓ | 922 |
| **8.2.3** | Xác minh dữ liệu đã xác thực được xóa khỏi bộ nhớ phía máy khách, chẳng hạn DOM của trình duyệt, sau khi máy khách hoặc phiên kết thúc. | ✓ | ✓ | ✓ | 922 |

## V8.3 Dữ liệu riêng tư nhạy cảm

Phần này giúp bảo vệ dữ liệu nhạy cảm khỏi việc bị tạo, đọc, cập nhật hoặc xóa mà không được phép, đặc biệt với số lượng lớn.

Việc tuân thủ phần này kéo theo việc tuân thủ V4 Kiểm soát truy cập, và đặc biệt là V4.2. Ví dụ, để bảo vệ chống cập nhật hoặc tiết lộ trái phép thông tin cá nhân nhạy cảm, cần tuân thủ V4.2.1. Hãy tuân thủ cả phần này và V4 để có phạm vi bao phủ đầy đủ.

Lưu ý: Các quy định và luật về quyền riêng tư, chẳng hạn Các nguyên tắc về quyền riêng tư của Úc APP-11 hoặc GDPR, ảnh hưởng trực tiếp đến cách ứng dụng phải triển khai việc lưu trữ, sử dụng và truyền thông tin cá nhân nhạy cảm. Mức độ ảnh hưởng trải rộng từ các hình phạt nghiêm khắc đến những lời khuyên đơn giản. Hãy tham khảo luật và quy định tại địa phương của bạn, đồng thời tham vấn chuyên gia về quyền riêng tư hoặc luật sư có chuyên môn khi cần.

| # | Mô tả | L1 | L2 | L3 | CWE |
| :---: | :--- | :---: | :---:| :---: | :---: |
| **8.3.1** | Xác minh dữ liệu nhạy cảm được gửi đến máy chủ trong phần thân (body) hoặc header của thông điệp HTTP, và các tham số query string của bất kỳ phương thức HTTP nào đều không chứa dữ liệu nhạy cảm. | ✓ | ✓ | ✓ | 319 |
| **8.3.2** | Xác minh người dùng có phương thức để xóa hoặc xuất dữ liệu của mình theo yêu cầu. | ✓ | ✓ | ✓ | 212 |
| **8.3.3** | Xác minh người dùng được cung cấp ngôn ngữ rõ ràng về việc thu thập và sử dụng thông tin cá nhân do họ cung cấp, và người dùng đã đồng ý chủ động (opt-in) cho việc sử dụng dữ liệu đó trước khi dữ liệu được sử dụng theo bất kỳ cách nào. | ✓ | ✓ | ✓ | 285 |
| **8.3.4** | Xác minh mọi dữ liệu nhạy cảm do ứng dụng tạo ra và xử lý đã được xác định, và bảo đảm có chính sách về cách xử lý dữ liệu nhạy cảm. ([C8](https://owasp.org/www-project-proactive-controls/#div-numbering)) | ✓ | ✓ | ✓ | 200 |
| **8.3.5** | Xác minh việc truy cập dữ liệu nhạy cảm được kiểm toán (không ghi nhật ký chính dữ liệu nhạy cảm đó), nếu dữ liệu được thu thập theo các chỉ thị bảo vệ dữ liệu liên quan hoặc khi yêu cầu ghi nhật ký truy cập. | | ✓ | ✓ | 532 |
| **8.3.6** | Xác minh thông tin nhạy cảm trong bộ nhớ được ghi đè ngay khi không còn cần thiết, bằng số không hoặc dữ liệu ngẫu nhiên, nhằm giảm thiểu các cuộc tấn công trích xuất bộ nhớ (memory dumping). | | ✓ | ✓ | 226 |
| **8.3.7** | Xác minh thông tin nhạy cảm hoặc riêng tư bắt buộc phải mã hóa được mã hóa bằng các thuật toán đã được phê duyệt, đảm bảo cả tính bí mật và tính toàn vẹn. ([C8](https://owasp.org/www-project-proactive-controls/#div-numbering)) | | ✓ | ✓ | 327 |
| **8.3.8** | Xác minh thông tin cá nhân nhạy cảm chịu sự phân loại lưu giữ dữ liệu, sao cho dữ liệu cũ hoặc lỗi thời được xóa tự động, theo lịch trình, hoặc khi tình huống yêu cầu. | | ✓ | ✓ | 285 |

Khi xem xét việc bảo vệ dữ liệu, một cân nhắc chính nên xoay quanh việc trích xuất hoặc sửa đổi hàng loạt, hoặc sử dụng quá mức. Ví dụ, nhiều hệ thống mạng xã hội chỉ cho phép người dùng thêm 100 người bạn mới mỗi ngày, nhưng các yêu cầu đó đến từ hệ thống nào thì không quan trọng. Một nền tảng ngân hàng có thể muốn chặn hơn 5 giao dịch mỗi giờ chuyển hơn 1000 euro đến các tổ chức bên ngoài. Yêu cầu của mỗi hệ thống có khả năng rất khác nhau, do đó việc quyết định thế nào là "bất thường" phải xét đến mô hình mối đe dọa và rủi ro nghiệp vụ. Các tiêu chí quan trọng là khả năng phát hiện, ngăn chặn, hoặc tốt hơn là chặn đứng các hành động hàng loạt bất thường như vậy.

## Tài liệu tham khảo

Để biết thêm thông tin, xem thêm:

* [Consider using Security Headers website to check security and anti-caching headers](https://securityheaders.io)
* [OWASP Secure Headers project](https://owasp.org/www-project-secure-headers/)
* [OWASP Privacy Risks Project](https://owasp.org/www-project-top-10-privacy-risks/)
* [OWASP User Privacy Protection Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/User_Privacy_Protection_Cheat_Sheet.html)
* [European Union General Data Protection Regulation (GDPR) overview](https://edps.europa.eu/data-protection_en)
* [European Union Data Protection Supervisor - Internet Privacy Engineering Network](https://edps.europa.eu/data-protection/ipen-internet-privacy-engineering-network_en)

---

<a id="phan-14"></a>

# V9 Truyền thông

## Mục tiêu kiểm soát

Bảo đảm rằng một ứng dụng được xác minh đáp ứng các yêu cầu cấp cao sau:

* Yêu cầu TLS hoặc mã hóa mạnh, bất kể mức độ nhạy cảm của nội dung.
* Tuân theo hướng dẫn mới nhất, bao gồm:
  * Lời khuyên về cấu hình
  * Các thuật toán và bộ mã hóa (cipher) được ưu tiên
* Tránh các thuật toán và cipher yếu hoặc sắp bị loại bỏ, trừ khi là phương án cuối cùng
* Vô hiệu hóa các thuật toán và cipher đã lỗi thời hoặc đã biết là không an toàn.

Trong phạm vi các yêu cầu này:

* Luôn cập nhật theo lời khuyên khuyến nghị của ngành về cấu hình TLS an toàn, vì lời khuyên này thay đổi thường xuyên (thường do các thuật toán và cipher hiện có bị phá vỡ nghiêm trọng).
* Sử dụng phiên bản mới nhất của các công cụ rà soát cấu hình TLS để thiết lập thứ tự ưu tiên và lựa chọn thuật toán.
* Kiểm tra cấu hình định kỳ để bảo đảm truyền thông an toàn luôn hiện diện và có hiệu lực.

## V9.1 Bảo mật truyền thông với máy khách

Bảo đảm mọi thông điệp của máy khách được gửi qua mạng được mã hóa, sử dụng TLS 1.2 trở lên.
Sử dụng các công cụ cập nhật để rà soát cấu hình phía máy khách một cách thường xuyên.

| # | Mô tả | L1 | L2 | L3 | CWE |
| :---: | :--- | :---: | :---:| :---: | :---: |
| **9.1.1** | Xác minh TLS được sử dụng cho mọi kết nối của máy khách, và không quay lui (fall back) về truyền thông không an toàn hoặc không mã hóa. ([C8](https://owasp.org/www-project-proactive-controls/#div-numbering)) | ✓ | ✓ | ✓ | 319 |
| **9.1.2** | Xác minh, bằng các công cụ kiểm thử TLS cập nhật, rằng chỉ các bộ mã hóa (cipher suite) mạnh được bật, và các cipher suite mạnh nhất được đặt ưu tiên. | ✓ | ✓ | ✓ | 326 |
| **9.1.3** | Xác minh chỉ các phiên bản giao thức TLS mới nhất được khuyến nghị được bật, chẳng hạn TLS 1.2 và TLS 1.3. Phiên bản mới nhất của giao thức TLS nên là lựa chọn ưu tiên. | ✓ | ✓ | ✓ | 326 |

## V9.2 Bảo mật truyền thông của máy chủ

Truyền thông của máy chủ không chỉ là HTTP. Các kết nối an toàn đến và đi từ các hệ thống khác, chẳng hạn hệ thống giám sát, công cụ quản trị, truy cập từ xa và ssh, middleware, cơ sở dữ liệu, mainframe, hệ thống đối tác hoặc nguồn bên ngoài &mdash; phải được thiết lập. Tất cả các kết nối này phải được mã hóa để ngăn tình trạng "cứng ở bên ngoài, nhưng bên trong lại dễ bị chặn bắt một cách tầm thường".

| # | Mô tả | L1 | L2 | L3 | CWE |
| :---: | :--- | :---: | :---:| :---: | :---: |
| **9.2.1** | Xác minh các kết nối đến và đi từ máy chủ sử dụng chứng chỉ TLS tin cậy. Khi dùng chứng chỉ do nội bộ tạo ra hoặc tự ký, máy chủ phải được cấu hình chỉ tin cậy các CA nội bộ cụ thể và các chứng chỉ tự ký cụ thể. Tất cả các chứng chỉ khác phải bị từ chối. | | ✓ | ✓ | 295 |
| **9.2.2** | Xác minh truyền thông được mã hóa, chẳng hạn TLS, được sử dụng cho mọi kết nối đến và đi, bao gồm cổng quản trị, giám sát, xác thực, lệnh gọi API hoặc web service, cơ sở dữ liệu, đám mây, serverless, mainframe, và các kết nối bên ngoài và đối tác. Máy chủ không được quay lui về các giao thức không an toàn hoặc không mã hóa. | | ✓ | ✓ | 319 |
| **9.2.3** | Xác minh mọi kết nối được mã hóa đến các hệ thống bên ngoài có liên quan đến thông tin hoặc chức năng nhạy cảm đều được xác thực. | | ✓ | ✓ | 287 |
| **9.2.4** | Xác minh việc thu hồi chứng chỉ phù hợp, chẳng hạn OCSP Stapling (Online Certificate Status Protocol), được bật và cấu hình. | | ✓ | ✓ | 299 |
| **9.2.5** | Xác minh các lỗi kết nối TLS phía backend được ghi nhật ký. | | | ✓ | 544 |

## Tài liệu tham khảo

Để biết thêm thông tin, xem thêm:

* [OWASP – TLS Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Transport_Layer_Protection_Cheat_Sheet.html)
* [OWASP - Pinning Guide](https://owasp.org/www-community/controls/Certificate_and_Public_Key_Pinning)
* Ghi chú về "Các chế độ TLS được phê duyệt":
    * Trước đây, ASVS tham chiếu đến tiêu chuẩn FIPS 140-2 của Hoa Kỳ, nhưng với một tiêu chuẩn toàn cầu, việc áp dụng các tiêu chuẩn của Hoa Kỳ có thể khó khăn, mâu thuẫn hoặc gây nhầm lẫn.
    * Một cách tốt hơn để đạt được sự tuân thủ mục 9.1 là xem xét các hướng dẫn như [Mozilla's Server Side TLS](https://wiki.mozilla.org/Security/Server_Side_TLS) hoặc [generate known good configurations](https://mozilla.github.io/server-side-tls/ssl-config-generator/), và sử dụng các công cụ đánh giá TLS đã biết và cập nhật để đạt được mức bảo mật mong muốn.

---

<a id="phan-15"></a>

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

---

<a id="phan-16"></a>

# V11 Logic nghiệp vụ

## Mục tiêu kiểm soát

Bảo đảm rằng một ứng dụng được xác minh đáp ứng các yêu cầu cấp cao sau:

* Luồng logic nghiệp vụ diễn ra tuần tự, được xử lý theo thứ tự, và không thể bị vượt qua.
* Logic nghiệp vụ bao gồm các giới hạn để phát hiện và ngăn chặn các cuộc tấn công tự động, chẳng hạn các khoản chuyển tiền nhỏ liên tục, hoặc thêm một triệu người bạn từng người một, v.v.
* Các luồng logic nghiệp vụ có giá trị cao đã xem xét các tình huống lạm dụng và các tác nhân độc hại, và có biện pháp bảo vệ chống các cuộc tấn công giả mạo (spoofing), can thiệp (tampering), tiết lộ thông tin và nâng cao đặc quyền.

## V11.1 Bảo mật logic nghiệp vụ

Bảo mật logic nghiệp vụ mang tính đặc thù đối với từng ứng dụng đến mức không có danh sách kiểm tra nào có thể áp dụng chung. Bảo mật logic nghiệp vụ phải được thiết kế ngay từ đầu để chống lại các mối đe dọa bên ngoài có khả năng xảy ra - không thể bổ sung bằng tường lửa ứng dụng web hoặc truyền thông an toàn. Chúng tôi khuyến nghị sử dụng mô hình hóa mối đe dọa trong các sprint thiết kế, chẳng hạn dùng OWASP Cornucopia hoặc các công cụ tương tự.

| # | Mô tả | L1 | L2 | L3 | CWE |
| :---: | :--- | :---: | :---:| :---: | :---: |
| **11.1.1** | Xác minh ứng dụng chỉ xử lý các luồng logic nghiệp vụ của cùng một người dùng theo đúng thứ tự các bước tuần tự và không bỏ qua bước nào.| ✓ | ✓ | ✓ | 841 |
| **11.1.2** | Xác minh ứng dụng chỉ xử lý các luồng logic nghiệp vụ mà mọi bước được xử lý trong khoảng thời gian thực tế của con người, nghĩa là các giao dịch không được gửi quá nhanh.| ✓ | ✓ | ✓ | 799 |
| **11.1.3** | Xác minh ứng dụng có các giới hạn phù hợp cho các hành động hoặc giao dịch nghiệp vụ cụ thể và được thực thi đúng trên cơ sở từng người dùng. | ✓ | ✓ | ✓ | 770 |
| **11.1.4** | Xác minh ứng dụng có các biện pháp kiểm soát chống tự động hóa (anti-automation) để bảo vệ chống các lệnh gọi quá mức, chẳng hạn rút trích dữ liệu hàng loạt, các yêu cầu logic nghiệp vụ, tải tệp lên, hoặc các cuộc tấn công từ chối dịch vụ. | ✓ | ✓ | ✓ | 770 |
| **11.1.5** | Xác minh ứng dụng có các giới hạn hoặc cơ chế kiểm tra hợp lệ về logic nghiệp vụ để bảo vệ chống các rủi ro hoặc mối đe dọa nghiệp vụ có khả năng xảy ra, được xác định bằng mô hình hóa mối đe dọa hoặc các phương pháp tương tự. | ✓ | ✓ | ✓ | 841 |
| **11.1.6** | Xác minh ứng dụng không gặp các vấn đề "Time Of Check to Time Of Use" (TOCTOU) hoặc các điều kiện chạy đua (race condition) khác đối với các thao tác nhạy cảm. | | ✓ | ✓ | 367 |
| **11.1.7** | Xác minh ứng dụng giám sát các sự kiện hoặc hoạt động bất thường từ góc độ logic nghiệp vụ. Ví dụ, các nỗ lực thực hiện hành động sai thứ tự hoặc các hành động mà người dùng bình thường sẽ không bao giờ thử. ([C9](https://owasp.org/www-project-proactive-controls/#div-numbering)) | | ✓ | ✓ | 754 |
| **11.1.8** | Xác minh ứng dụng có cảnh báo có thể cấu hình khi phát hiện các cuộc tấn công tự động hoặc hoạt động bất thường. | | ✓ | ✓ | 390 |

## Tài liệu tham khảo

Để biết thêm thông tin, xem thêm:

* [OWASP Web Security Testing Guide 4.1: Business Logic Testing](https://owasp.org/www-project-web-security-testing-guide/v41/4-Web_Application_Security_Testing/10-Business_Logic_Testing/README.html)
* Chống tự động hóa có thể đạt được theo nhiều cách, bao gồm việc sử dụng [OWASP AppSensor](https://github.com/jtmelton/appsensor) và [OWASP Automated Threats to Web Applications](https://owasp.org/www-project-automated-threats-to-web-applications/)
* [OWASP AppSensor](https://github.com/jtmelton/appsensor) cũng có thể hỗ trợ Phát hiện và Phản ứng với tấn công.
* [OWASP Cornucopia](https://owasp.org/www-project-cornucopia/)

---

<a id="phan-17"></a>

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

---

<a id="phan-18"></a>

# V13 API và Dịch vụ Web

## Mục tiêu kiểm soát

Bảo đảm rằng một ứng dụng được xác minh có sử dụng các API tầng dịch vụ đáng tin cậy (thường dùng JSON, XML hoặc GraphQL) có:

* Xác thực, quản lý phiên và phân quyền đầy đủ cho tất cả các dịch vụ web.
* Kiểm tra hợp lệ đầu vào của tất cả các tham số chuyển từ mức tin cậy thấp lên mức tin cậy cao hơn.
* Các biện pháp kiểm soát bảo mật hiệu quả cho mọi loại API, bao gồm API đám mây và Serverless.

Vui lòng đọc chương này kết hợp với tất cả các chương khác ở cùng cấp độ; chúng tôi không còn lặp lại các vấn đề về xác thực hoặc quản lý phiên API.

## V13.1 Bảo mật dịch vụ web chung

| # | Mô tả | L1 | L2 | L3 | CWE |
| :---: | :--- | :---: | :---:| :---: | :---: |
| **13.1.1** | Xác minh rằng tất cả các thành phần của ứng dụng sử dụng cùng các bộ mã hóa (encoding) và bộ phân tích cú pháp (parser) để tránh các cuộc tấn công phân tích cú pháp khai thác sự khác biệt trong cách xử lý URI hoặc tệp, vốn có thể được dùng trong các cuộc tấn công SSRF và RFI. | ✓ | ✓ | ✓ | 116 |
| **13.1.2** | [ĐÃ XÓA, TRÙNG VỚI 4.3.1] | | | | |
| **13.1.3** | Xác minh các URL của API không để lộ thông tin nhạy cảm, chẳng hạn khóa API, token phiên, v.v. | ✓ | ✓ | ✓ | 598 |
| **13.1.4** | Xác minh rằng các quyết định phân quyền được đưa ra ở cả cấp URI, được thực thi bằng bảo mật lập trình hoặc khai báo tại controller hoặc router, và ở cấp tài nguyên, được thực thi bằng quyền hạn dựa trên mô hình. | | ✓ | ✓ | 285 |
| **13.1.5** | Xác minh rằng các yêu cầu chứa loại nội dung (content type) không mong đợi hoặc bị thiếu bị từ chối với các tiêu đề phù hợp (mã trạng thái phản hồi HTTP 406 Unacceptable hoặc 415 Unsupported Media Type). | | ✓ | ✓ | 434 |

## V13.2 Dịch vụ web RESTful

Việc kiểm tra hợp lệ bằng JSON schema đang ở giai đoạn dự thảo của quá trình tiêu chuẩn hóa (xem tài liệu tham khảo). Khi cân nhắc sử dụng kiểm tra hợp lệ bằng JSON schema, vốn là thực hành tốt nhất cho các dịch vụ web RESTful, hãy cân nhắc sử dụng thêm các chiến lược kiểm tra hợp lệ dữ liệu sau kết hợp với kiểm tra hợp lệ bằng JSON schema:

* Kiểm tra hợp lệ khi phân tích cú pháp đối tượng JSON, chẳng hạn có phần tử bị thiếu hoặc thừa hay không.
* Kiểm tra hợp lệ các giá trị của đối tượng JSON bằng các phương pháp kiểm tra đầu vào tiêu chuẩn, chẳng hạn kiểu dữ liệu, định dạng dữ liệu, độ dài, v.v.
* và kiểm tra hợp lệ chính thức bằng JSON schema.

Khi tiêu chuẩn kiểm tra hợp lệ JSON schema được chính thức hóa, ASVS sẽ cập nhật hướng dẫn trong lĩnh vực này. Hãy theo dõi cẩn thận bất kỳ thư viện kiểm tra hợp lệ JSON schema nào đang sử dụng, vì chúng cần được cập nhật thường xuyên cho đến khi tiêu chuẩn được chính thức hóa và các lỗi trong các bản triển khai tham chiếu được khắc phục.

| # | Mô tả | L1 | L2 | L3 | CWE |
| :---: | :--- | :---: | :---:| :---: | :---: |
| **13.2.1** | Xác minh rằng các phương thức HTTP RESTful được bật là lựa chọn hợp lệ cho người dùng hoặc hành động, chẳng hạn ngăn người dùng thông thường sử dụng DELETE hoặc PUT trên API hoặc tài nguyên được bảo vệ. | ✓ | ✓ | ✓ | 650 |
| **13.2.2** | Xác minh rằng việc kiểm tra hợp lệ bằng JSON schema được áp dụng và được xác minh trước khi chấp nhận đầu vào. | ✓ | ✓ | ✓ | 20 |
| **13.2.3** | Xác minh rằng các dịch vụ web RESTful sử dụng cookie được bảo vệ khỏi Cross-Site Request Forgery bằng ít nhất một hoặc nhiều biện pháp sau: mẫu double submit cookie, CSRF nonce, hoặc kiểm tra tiêu đề yêu cầu Origin. | ✓ | ✓ | ✓ | 352 |
| **13.2.4** | [ĐÃ XÓA, TRÙNG VỚI 11.1.4] | | | | |
| **13.2.5** | Xác minh rằng các dịch vụ REST kiểm tra tường minh Content-Type đến là loại mong đợi, chẳng hạn application/xml hoặc application/json. | | ✓ | ✓ | 436 |
| **13.2.6** | Xác minh rằng các tiêu đề thông điệp và payload là đáng tin cậy và không bị sửa đổi trong quá trình truyền. Yêu cầu mã hóa mạnh cho việc truyền tải (chỉ TLS) có thể đủ trong nhiều trường hợp vì nó cung cấp cả bảo vệ tính bảo mật và tính toàn vẹn. Chữ ký số theo từng thông điệp có thể cung cấp thêm mức đảm bảo bên cạnh các biện pháp bảo vệ ở tầng truyền tải cho các ứng dụng có yêu cầu bảo mật cao, nhưng đi kèm độ phức tạp và rủi ro bổ sung cần cân nhắc so với lợi ích. | | ✓ | ✓ | 345 |

## V13.3 Dịch vụ web SOAP

| # | Mô tả | L1 | L2 | L3 | CWE |
| :---: | :--- | :---: | :---:| :---: | :---: |
| **13.3.1** | Xác minh rằng việc kiểm tra hợp lệ bằng XSD schema được thực hiện để bảo đảm tài liệu XML có cấu trúc đúng, sau đó kiểm tra hợp lệ từng trường đầu vào trước khi bất kỳ xử lý nào đối với dữ liệu đó diễn ra. | ✓ | ✓ | ✓ | 20 |
| **13.3.2** | Xác minh rằng payload của thông điệp được ký bằng WS-Security để bảo đảm việc truyền tải đáng tin cậy giữa máy khách và dịch vụ. | | ✓ | ✓ | 345 |

Lưu ý: Do các vấn đề về tấn công XXE đối với DTD, không nên sử dụng kiểm tra hợp lệ DTD, và việc đánh giá DTD của framework phải bị vô hiệu hóa theo các yêu cầu nêu trong V14 Cấu hình.

## V13.4 GraphQL

| # | Mô tả | L1 | L2 | L3 | CWE |
| :---: | :--- | :---: | :---:| :---: | :---: |
| **13.4.1** | Xác minh rằng danh sách cho phép truy vấn (query allow list) hoặc sự kết hợp giữa giới hạn độ sâu và giới hạn số lượng được sử dụng để ngăn chặn từ chối dịch vụ (DoS) đối với GraphQL hoặc biểu thức tầng dữ liệu do các truy vấn lồng nhau tốn kém. Đối với các kịch bản nâng cao hơn, nên sử dụng phân tích chi phí truy vấn. | | ✓ | ✓ | 770 |
| **13.4.2** | Xác minh rằng logic phân quyền của GraphQL hoặc tầng dữ liệu khác nên được triển khai ở tầng logic nghiệp vụ thay vì tầng GraphQL. | | ✓ | ✓ | 285 |

## Tài liệu tham khảo

Để biết thêm thông tin, xem thêm:

* [OWASP Serverless Top 10](https://github.com/OWASP/Serverless-Top-10-Project/raw/master/OWASP-Top-10-Serverless-Interpretation-en.pdf)
* [OWASP Serverless Project](https://owasp.org/www-project-serverless-top-10/)
* [OWASP Testing Guide 4.0: Configuration and Deployment Management Testing](https://owasp.org/www-project-web-security-testing-guide/v41/4-Web_Application_Security_Testing/02-Configuration_and_Deployment_Management_Testing/README.html)
* [OWASP Cross-Site Request Forgery cheat sheet](https://cheatsheetseries.owasp.org/cheatsheets/Cross-Site_Request_Forgery_Prevention_Cheat_Sheet.html)
* [OWASP XML External Entity Prevention Cheat Sheet - General Guidance](https://cheatsheetseries.owasp.org/cheatsheets/XML_External_Entity_Prevention_Cheat_Sheet.html#general-guidance)
* [JSON Web Tokens (and Signing)](https://jwt.io/)
* [REST Security Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/REST_Security_Cheat_Sheet.html)
* [JSON Schema](https://json-schema.org/specification.html)
* [XML DTD Entity Attacks](https://www.vsecurity.com/download/publications/XMLDTDEntityAttacks.pdf)
* [Orange Tsai - A new era of SSRF Exploiting URL Parser In Trending Programming Languages](https://www.blackhat.com/docs/us-17/thursday/us-17-Tsai-A-New-Era-Of-SSRF-Exploiting-URL-Parser-In-Trending-Programming-Languages.pdf)

---

<a id="phan-19"></a>

# V14 Cấu hình

## Mục tiêu kiểm soát

Bảo đảm rằng một ứng dụng được xác minh có:

* Một môi trường build an toàn, có thể lặp lại và có thể tự động hóa.
* Việc quản lý thư viện bên thứ ba, phụ thuộc (dependency) và cấu hình được củng cố (hardening) sao cho các thành phần lỗi thời hoặc không an toàn không được ứng dụng đưa vào.

Cấu hình của ứng dụng ngay khi cài đặt (out of the box) phải an toàn để đưa lên Internet, nghĩa là một cấu hình mặc định an toàn.

## V14.1 Build và Triển khai

Các build pipeline là nền tảng cho bảo mật có thể lặp lại - mỗi khi phát hiện điều gì không an toàn, có thể khắc phục trong mã nguồn, các script build hoặc triển khai, và kiểm thử tự động. Chúng tôi đặc biệt khuyến khích sử dụng các build pipeline có kiểm tra bảo mật và phụ thuộc tự động, cảnh báo hoặc làm hỏng build để ngăn các vấn đề bảo mật đã biết được triển khai lên môi trường production. Các bước thủ công thực hiện không đều đặn trực tiếp dẫn đến các sai sót bảo mật có thể tránh được.

Khi ngành công nghiệp chuyển sang mô hình DevSecOps, điều quan trọng là bảo đảm tính sẵn sàng và toàn vẹn liên tục của việc triển khai và cấu hình để đạt được trạng thái "known good" (đã biết là tốt). Trước đây, nếu một hệ thống bị tấn công, phải mất từ vài ngày đến vài tháng để chứng minh rằng không có xâm nhập nào nữa xảy ra. Ngày nay, với sự xuất hiện của hạ tầng định nghĩa bằng phần mềm, triển khai A/B nhanh không gián đoạn, và các bản build container hóa tự động, có thể tự động và liên tục build, củng cố và triển khai một bản thay thế "known good" cho bất kỳ hệ thống nào bị xâm phạm.

Nếu các mô hình truyền thống vẫn đang được sử dụng, thì phải thực hiện các bước thủ công để củng cố và sao lưu cấu hình đó nhằm cho phép thay thế nhanh chóng các hệ thống bị xâm phạm bằng các hệ thống có độ toàn vẹn cao, không bị xâm phạm.

Việc tuân thủ phần này đòi hỏi một hệ thống build tự động, và quyền truy cập vào các script build và triển khai.

| # | Mô tả | L1 | L2 | L3 | CWE |
| :---: | :--- | :---: | :---:| :---: | :---: |
| **14.1.1** | Xác minh rằng các quy trình build và triển khai ứng dụng được thực hiện một cách an toàn và có thể lặp lại, chẳng hạn tự động hóa CI / CD, quản lý cấu hình tự động, và các script triển khai tự động. | | ✓ | ✓ | |
| **14.1.2** | Xác minh rằng các cờ trình biên dịch (compiler flags) được cấu hình để bật tất cả các biện pháp bảo vệ và cảnh báo tràn bộ đệm (buffer overflow) hiện có, bao gồm ngẫu nhiên hóa stack, ngăn thực thi dữ liệu (data execution prevention), và làm hỏng build nếu phát hiện các thao tác con trỏ, bộ nhớ, chuỗi định dạng, số nguyên hoặc chuỗi không an toàn. | | ✓ | ✓ | 120 |
| **14.1.3** | Xác minh rằng cấu hình máy chủ được củng cố theo khuyến nghị của máy chủ ứng dụng và các framework đang sử dụng. | | ✓ | ✓ | 16 |
| **14.1.4** | Xác minh rằng ứng dụng, cấu hình và tất cả các phụ thuộc có thể được triển khai lại bằng các script triển khai tự động, được xây dựng từ một runbook đã được tài liệu hóa và kiểm thử trong một khoảng thời gian hợp lý, hoặc được khôi phục từ bản sao lưu kịp thời. | | ✓ | ✓ | |
| **14.1.5** | Xác minh rằng các quản trị viên được ủy quyền có thể xác minh tính toàn vẹn của tất cả các cấu hình liên quan đến bảo mật để phát hiện sự can thiệp. | | | ✓ | |

## V14.2 Phụ thuộc

Quản lý phụ thuộc là yếu tố then chốt cho việc vận hành an toàn của mọi ứng dụng thuộc mọi loại. Việc không cập nhật các phụ thuộc lỗi thời hoặc không an toàn là nguyên nhân gốc rễ của các cuộc tấn công lớn nhất và tốn kém nhất cho đến nay.

Lưu ý: Ở Cấp độ 1, việc tuân thủ 14.2.1 liên quan đến quan sát hoặc phát hiện các thư viện và thành phần phía máy khách và khác, thay vì phân tích mã tĩnh hoặc phân tích phụ thuộc tại thời điểm build chính xác hơn. Các kỹ thuật chính xác hơn này có thể được phát hiện thông qua phỏng vấn nếu cần.

| # | Mô tả | L1 | L2 | L3 | CWE |
| :---: | :--- | :---: | :---:| :---: | :---: |
| **14.2.1** | Xác minh rằng tất cả các thành phần đều được cập nhật, tốt nhất là sử dụng công cụ kiểm tra phụ thuộc trong quá trình build hoặc biên dịch. ([C2](https://owasp.org/www-project-proactive-controls/#div-numbering)) | ✓ | ✓ | ✓ | 1026 |
| **14.2.2** | Xác minh rằng tất cả các tính năng, tài liệu, ứng dụng mẫu và cấu hình không cần thiết đều được gỡ bỏ. | ✓ | ✓ | ✓ | 1002 |
| **14.2.3** | Xác minh rằng nếu các tài sản của ứng dụng, chẳng hạn thư viện JavaScript, CSS hoặc web font, được lưu trữ bên ngoài trên Mạng phân phối nội dung (CDN) hoặc nhà cung cấp bên ngoài, thì Subresource Integrity (SRI) được sử dụng để xác thực tính toàn vẹn của tài sản. | ✓ | ✓ | ✓ | 829 |
| **14.2.4** | Xác minh rằng các thành phần bên thứ ba đến từ các kho (repository) được xác định trước, đáng tin cậy và được duy trì liên tục. ([C2](https://owasp.org/www-project-proactive-controls/#div-numbering)) | | ✓ | ✓ | 829 |
| **14.2.5** | Xác minh rằng một Software Bill of Materials (SBOM) được duy trì cho tất cả các thư viện bên thứ ba đang sử dụng. ([C2](https://owasp.org/www-project-proactive-controls/#div-numbering)) | | ✓ | ✓ | |
| **14.2.6** | Xác minh rằng bề mặt tấn công được giảm bằng cách đặt các thư viện bên thứ ba vào sandbox hoặc đóng gói chúng để chỉ phơi bày hành vi cần thiết cho ứng dụng. ([C2](https://owasp.org/www-project-proactive-controls/#div-numbering)) | | ✓ | ✓ | 265 |

## V14.3 Tiết lộ bảo mật ngoài ý muốn

Cấu hình cho môi trường production cần được củng cố để bảo vệ chống các cuộc tấn công phổ biến, chẳng hạn console gỡ lỗi (debug), nâng cao rào cản đối với các cuộc tấn công Cross-site Scripting (XSS) và Remote File Inclusion (RFI), và loại bỏ các "lỗ hổng" khám phá thông tin tầm thường vốn là dấu hiệu không mong muốn của nhiều báo cáo kiểm thử xâm nhập. Nhiều vấn đề trong số này hiếm khi được đánh giá là rủi ro đáng kể, nhưng chúng được kết hợp chuỗi với các lỗ hổng khác. Nếu các vấn đề này không xuất hiện theo mặc định, rào cản trước khi hầu hết các cuộc tấn công thành công sẽ được nâng cao.

| # | Mô tả | L1 | L2 | L3 | CWE |
| :---: | :--- | :---: | :---:| :---: | :---: |
| **14.3.1** | [ĐÃ XÓA, TRÙNG VỚI 7.4.1] | | | | |
| **14.3.2** | Xác minh rằng các chế độ gỡ lỗi của máy chủ web hoặc máy chủ ứng dụng và của framework ứng dụng bị vô hiệu hóa trong production để loại bỏ các tính năng gỡ lỗi, console dành cho nhà phát triển và các tiết lộ bảo mật ngoài ý muốn. | ✓ | ✓ | ✓ | 497 |
| **14.3.3** | Xác minh rằng các tiêu đề HTTP hoặc bất kỳ phần nào của phản hồi HTTP không để lộ thông tin phiên bản chi tiết của các thành phần hệ thống. | ✓ | ✓ | ✓ | 200 |

## V14.4 Tiêu đề bảo mật HTTP

| # | Mô tả | L1 | L2 | L3 | CWE |
| :---: | :--- | :---: | :---:| :---: | :---: |
| **14.4.1** | Xác minh rằng mọi phản hồi HTTP đều chứa tiêu đề Content-Type. Đồng thời chỉ định một bộ ký tự an toàn (ví dụ UTF-8, ISO-8859-1) nếu loại nội dung là text/*, /+xml và application/xml. Nội dung phải khớp với tiêu đề Content-Type được cung cấp. | ✓ | ✓ | ✓ | 173 |
| **14.4.2** | Xác minh rằng tất cả các phản hồi API đều chứa tiêu đề Content-Disposition: attachment; filename="api.json" (hoặc tên tệp phù hợp khác cho loại nội dung). | ✓ | ✓ | ✓ | 116 |
| **14.4.3** | Xác minh rằng có tiêu đề phản hồi Content Security Policy (CSP) giúp giảm thiểu tác động của các cuộc tấn công XSS như các lỗ hổng chèn HTML, DOM, JSON và JavaScript. | ✓ | ✓ | ✓ | 1021 |
| **14.4.4** | Xác minh rằng tất cả các phản hồi đều chứa tiêu đề X-Content-Type-Options: nosniff. | ✓ | ✓ | ✓ | 116 |
| **14.4.5** | Xác minh rằng tiêu đề Strict-Transport-Security được đưa vào tất cả các phản hồi và cho tất cả các tên miền phụ, chẳng hạn Strict-Transport-Security: max-age=15724800; includeSubdomains. | ✓ | ✓ | ✓ | 523 |
| **14.4.6** | Xác minh rằng tiêu đề Referrer-Policy phù hợp được đưa vào để tránh để lộ thông tin nhạy cảm trong URL qua tiêu đề Referer cho các bên không đáng tin cậy. | ✓ | ✓ | ✓ | 116 |
| **14.4.7** | Xác minh rằng nội dung của ứng dụng web mặc định không thể được nhúng vào trang web của bên thứ ba và việc nhúng các tài nguyên cụ thể chỉ được cho phép khi cần thiết bằng cách sử dụng các tiêu đề phản hồi Content-Security-Policy: frame-ancestors và X-Frame-Options phù hợp. | ✓ | ✓ | ✓ | 1021 |

## V14.5 Kiểm tra hợp lệ tiêu đề yêu cầu HTTP

| # | Mô tả | L1 | L2 | L3 | CWE |
| :---: | :--- | :---: | :---:| :---: | :---: |
| **14.5.1** | Xác minh rằng máy chủ ứng dụng chỉ chấp nhận các phương thức HTTP mà ứng dụng/API đang sử dụng, bao gồm cả OPTIONS pre-flight, và ghi nhật ký/cảnh báo đối với bất kỳ yêu cầu nào không hợp lệ với ngữ cảnh ứng dụng. | ✓ | ✓ | ✓ | 749 |
| **14.5.2** | Xác minh rằng tiêu đề Origin được cung cấp không được sử dụng cho các quyết định xác thực hoặc kiểm soát truy cập, vì tiêu đề Origin có thể dễ dàng bị kẻ tấn công thay đổi. | ✓ | ✓ | ✓ | 346 |
| **14.5.3** | Xác minh rằng tiêu đề Access-Control-Allow-Origin của Cross-Origin Resource Sharing (CORS) sử dụng danh sách cho phép nghiêm ngặt gồm các tên miền và tên miền phụ đáng tin cậy để đối chiếu và không hỗ trợ origin "null". | ✓ | ✓ | ✓ | 346 |
| **14.5.4** | Xác minh rằng các tiêu đề HTTP do proxy đáng tin cậy hoặc các thiết bị SSO thêm vào, chẳng hạn bearer token, được ứng dụng xác thực. | | ✓ | ✓ | 306 |

## Tài liệu tham khảo

Để biết thêm thông tin, xem thêm:

* [OWASP Web Security Testing Guide 4.1: Testing for HTTP Verb Tampering]( https://owasp.org/www-project-web-security-testing-guide/v41/4-Web_Application_Security_Testing/07-Input_Validation_Testing/03-Testing_for_HTTP_Verb_Tampering.html)
* Việc thêm Content-Disposition vào các phản hồi API giúp ngăn chặn nhiều cuộc tấn công dựa trên sự hiểu nhầm về kiểu MIME giữa máy khách và máy chủ, và tùy chọn "filename" đặc biệt giúp ngăn chặn [các cuộc tấn công Reflected File Download.](https://www.blackhat.com/docs/eu-14/materials/eu-14-Hafif-Reflected-File-Download-A-New-Web-Attack-Vector.pdf)
* [Content Security Policy Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Content_Security_Policy_Cheat_Sheet.html)
* [Exploiting CORS misconfiguration for BitCoins and Bounties](https://portswigger.net/blog/exploiting-cors-misconfigurations-for-bitcoins-and-bounties)
* [OWASP Web Security Testing Guide 4.1: Configuration and Deployment Management Testing](https://owasp.org/www-project-web-security-testing-guide/v41/4-Web_Application_Security_Testing/02-Configuration_and_Deployment_Management_Testing/README.html)
* [Sandboxing third party components](https://cheatsheetseries.owasp.org/cheatsheets/Third_Party_Javascript_Management_Cheat_Sheet.html#sandboxing-content)

---

<a id="phan-20"></a>

# Phụ lục A: Thuật ngữ (Glossary)

- **Address Space Layout Randomization** (ASLR) - Kỹ thuật làm cho việc khai thác các lỗi hỏng bộ nhớ (memory corruption) khó khăn hơn.
- **Allow list** (danh sách cho phép) - Danh sách dữ liệu hoặc thao tác được phép, ví dụ danh sách các ký tự được phép khi kiểm tra đầu vào.
- **Application Security** (An toàn ứng dụng) - An toàn ở cấp ứng dụng tập trung vào việc phân tích các thành phần cấu thành tầng ứng dụng của Mô hình tham chiếu Kết nối các Hệ thống Mở (OSI Model), thay vì tập trung vào, chẳng hạn, hệ điều hành bên dưới hoặc các mạng được kết nối.
- **Application Security Verification** (Xác minh an toàn ứng dụng) - Việc đánh giá kỹ thuật một ứng dụng theo OWASP ASVS.
- **Application Security Verification Report** (Báo cáo xác minh an toàn ứng dụng) - Báo cáo ghi lại các kết quả tổng thể và phân tích hỗ trợ do đơn vị xác minh (verifier) tạo ra cho một ứng dụng cụ thể.
- **Authentication** (Xác thực) - Việc xác minh danh tính mà người dùng ứng dụng tuyên bố.
- **Automated Verification** (Xác minh tự động) - Việc sử dụng các công cụ tự động (công cụ phân tích động, công cụ phân tích tĩnh, hoặc cả hai) dùng chữ ký lỗ hổng để tìm vấn đề.
- **Black box testing** (Kiểm thử hộp đen) - Phương pháp kiểm thử phần mềm xem xét chức năng của ứng dụng mà không nhìn vào cấu trúc hay cách hoạt động bên trong.
- **Component** (Thành phần) - Một đơn vị mã độc lập, cùng các giao diện đĩa và mạng liên quan, giao tiếp với các thành phần khác.
- **Cross-Site Scripting** (XSS) - Lỗ hổng bảo mật thường gặp trong các ứng dụng web, cho phép chèn các script phía client vào nội dung.
- **Cryptographic module** (Mô-đun mật mã) - Phần cứng, phần mềm và/hoặc phần sụn (firmware) triển khai các thuật toán mật mã và/hoặc sinh khóa mật mã.
- **Common Weakness Enumeration** (CWE) - Danh sách các điểm yếu an toàn phần mềm phổ biến do cộng đồng xây dựng. Nó đóng vai trò ngôn ngữ chung, thước đo cho các công cụ bảo mật phần mềm, và là nền tảng cho các nỗ lực nhận diện, giảm thiểu và ngăn ngừa điểm yếu.
- **Design Verification** (Xác minh thiết kế) - Việc đánh giá kỹ thuật kiến trúc an toàn của một ứng dụng.
- **Dynamic Application Security Testing** (DAST) - Các công nghệ được thiết kế để phát hiện những điều kiện cho thấy lỗ hổng bảo mật trong ứng dụng ở trạng thái đang chạy.
- **Dynamic Verification** (Xác minh động) - Việc sử dụng các công cụ tự động dùng chữ ký lỗ hổng để tìm vấn đề trong quá trình ứng dụng thực thi.
- **Fast IDentity Online** (FIDO) - Tập hợp các tiêu chuẩn xác thực cho phép sử dụng nhiều phương thức xác thực khác nhau, gồm sinh trắc học, Trusted Platform Module (TPM), token bảo mật USB, v.v.
- **Globally Unique Identifier** (GUID) - Số tham chiếu duy nhất được dùng làm định danh trong phần mềm.
- **Hyper Text Transfer Protocol** (HTTPS) - Giao thức tầng ứng dụng cho các hệ thống thông tin siêu phương tiện (hypermedia) phân tán, cộng tác. Đây là nền tảng của truyền dữ liệu trên World Wide Web.
- **Hardcoded keys** (Khóa mã hóa cứng) - Các khóa mật mã được lưu trên hệ thống tệp, dù trong mã, chú thích hay tệp.
- **Hardware Security Module** (HSM) - Thành phần phần cứng có khả năng lưu trữ khóa mật mã và các bí mật khác một cách được bảo vệ.
- **Hibernate Query Language** (HQL) - Ngôn ngữ truy vấn có hình thức tương tự SQL, được thư viện ORM Hibernate sử dụng.
- **Input Validation** (Kiểm tra đầu vào) - Việc chuẩn hóa (canonicalization) và kiểm tra đầu vào không tin cậy của người dùng.
- **Malicious Code** (Mã độc hại) - Mã được đưa vào ứng dụng trong quá trình phát triển mà chủ sở hữu ứng dụng không hay biết, nhằm vượt qua chính sách an toàn dự định của ứng dụng. Không giống với malware như virus hay sâu (worm)!
- **Malware** (Phần mềm độc hại) - Mã thực thi được đưa vào ứng dụng trong thời gian chạy mà người dùng hoặc quản trị viên ứng dụng không hay biết.
- **Open Web Application Security Project** (OWASP) - Open Web Application Security Project (OWASP) là một cộng đồng mở, miễn phí trên toàn thế giới, tập trung vào việc cải thiện an toàn của phần mềm ứng dụng. Sứ mệnh của chúng tôi là làm cho an toàn ứng dụng trở nên "nhìn thấy được", để các cá nhân và tổ chức có thể đưa ra quyết định sáng suốt về rủi ro an toàn ứng dụng. Xem: https://www.owasp.org/
- **One-time Password** (OTP) - Mật khẩu được sinh duy nhất để dùng cho một lần.
- **Object-relational Mapping** (ORM) - Hệ thống cho phép một cơ sở dữ liệu quan hệ/dạng bảng được tham chiếu và truy vấn trong chương trình ứng dụng thông qua một mô hình đối tượng tương thích với ứng dụng.
- **Password-Based Key Derivation Function 2** (PBKDF2) - Thuật toán một chiều đặc biệt dùng để tạo khóa mật mã mạnh từ một văn bản đầu vào (như mật khẩu) và một giá trị salt ngẫu nhiên bổ sung, nhờ đó có thể làm cho việc dò mật khẩu ngoại tuyến khó hơn nếu lưu giá trị kết quả thay vì mật khẩu gốc.
- **Personally Identifiable Information** (PII) - là thông tin có thể dùng riêng lẻ hoặc kết hợp với thông tin khác để nhận dạng, liên hệ hoặc định vị một cá nhân, hoặc để nhận dạng một cá nhân trong ngữ cảnh.
- **Position-independent executable** (PIE) - Một khối mã máy mà khi được đặt ở một vị trí bất kỳ trong bộ nhớ chính vẫn thực thi đúng bất kể địa chỉ tuyệt đối của nó.
- **Public Key Infrastructure** (PKI) - Cơ chế gắn khóa công khai với danh tính tương ứng của các thực thể. Việc gắn kết được thiết lập thông qua quá trình đăng ký và cấp chứng chỉ tại và bởi một tổ chức cấp chứng chỉ (CA).
- **Public Switched Telephone Network** (PSTN) - Mạng điện thoại truyền thống, bao gồm cả điện thoại cố định và điện thoại di động.
- **Relying Party** (RP) - Thường là ứng dụng dựa vào việc người dùng đã xác thực với một nhà cung cấp xác thực riêng biệt. Ứng dụng dựa vào một loại token hoặc một tập hợp các khẳng định (assertion) có chữ ký do nhà cung cấp xác thực đó cung cấp để tin rằng người dùng đúng là người họ tự nhận.
- **Static application security testing** (SAST) - Tập hợp các công nghệ được thiết kế để phân tích mã nguồn, byte code và tệp nhị phân của ứng dụng nhằm tìm các điều kiện lập trình và thiết kế cho thấy lỗ hổng bảo mật. Các giải pháp SAST phân tích ứng dụng từ "bên trong ra ngoài" ở trạng thái không chạy.
- **Software development lifecycle** (SDLC) - Quy trình từng bước phát triển phần mềm, đi từ các yêu cầu ban đầu đến triển khai và bảo trì.
- **Security Architecture** (Kiến trúc an toàn) - Sự trừu tượng hóa thiết kế của ứng dụng, xác định và mô tả nơi nào và bằng cách nào các biện pháp kiểm soát an toàn được sử dụng, đồng thời xác định và mô tả vị trí và mức độ nhạy cảm của cả dữ liệu người dùng và dữ liệu ứng dụng.
- **Security Configuration** (Cấu hình an toàn) - Cấu hình thời gian chạy của ứng dụng ảnh hưởng đến cách các biện pháp kiểm soát an toàn được sử dụng.
- **Security Control** (Biện pháp kiểm soát an toàn) - Chức năng hoặc thành phần thực hiện một kiểm tra an toàn (ví dụ: kiểm tra kiểm soát truy cập) hoặc khi được gọi sẽ tạo ra một tác động an toàn (ví dụ: sinh bản ghi kiểm toán).
- **Server-side Request Forgery** (SSRF) - Cuộc tấn công lạm dụng chức năng trên máy chủ để đọc hoặc cập nhật các tài nguyên nội bộ bằng cách cung cấp hoặc sửa đổi một URL mà mã chạy trên máy chủ sẽ đọc hoặc gửi dữ liệu tới.
- **Single Sign-on Authentication** (SSO) - Xảy ra khi người dùng đăng nhập vào một ứng dụng và sau đó được tự động đăng nhập vào các ứng dụng khác mà không phải xác thực lại. Ví dụ, khi bạn đăng nhập Google, khi truy cập các dịch vụ khác của Google như YouTube, Google Docs và Gmail, bạn sẽ được tự động đăng nhập.
- **SQL Injection** (SQLi) - Kỹ thuật chèn mã dùng để tấn công các ứng dụng hướng dữ liệu, trong đó các câu lệnh SQL độc hại được chèn vào một điểm nhập.
- **SVG** - Scalable Vector Graphics
- **Time-based OTP** - Phương pháp sinh OTP trong đó thời gian hiện tại là một phần của thuật toán sinh mật khẩu.
- **Threat Modeling** (Mô hình hóa mối đe dọa) - Kỹ thuật gồm việc xây dựng các kiến trúc an toàn ngày càng được tinh chỉnh để xác định các tác nhân đe dọa, vùng an toàn, biện pháp kiểm soát an toàn, và các tài sản kỹ thuật cùng kinh doanh quan trọng.
- **Transport Layer Security** (TLS) - Các giao thức mật mã cung cấp an toàn truyền thông qua kết nối mạng.
- **Trusted Platform Module** (TPM) - Một loại HSM thường được gắn vào một thành phần phần cứng lớn hơn như bo mạch chủ và đóng vai trò "gốc tin cậy" (root of trust) cho hệ thống đó.
- **Two-factor authentication** (2FA) - Bổ sung một cấp xác thực thứ hai cho việc đăng nhập tài khoản.
- **Universal 2nd Factor** (U2F) - Một trong những tiêu chuẩn do FIDO tạo ra riêng cho việc cho phép dùng khóa bảo mật USB hoặc NFC làm yếu tố xác thực thứ hai.
- **URI/URL/URL fragments** - Uniform Resource Identifier là chuỗi ký tự dùng để xác định một tên hoặc một tài nguyên web. Uniform Resource Locator thường được dùng làm tham chiếu đến một tài nguyên.
- **Verifier** (Đơn vị xác minh) - Người hoặc nhóm rà soát một ứng dụng theo các yêu cầu của OWASP ASVS.
- **What You See Is What You Get** (WYSIWYG) - Loại trình soạn thảo nội dung phong phú hiển thị nội dung thực tế sẽ trông như thế nào khi được kết xuất, thay vì hiển thị mã điều khiển việc kết xuất.
- **X.509 Certificate** (Chứng chỉ X.509) - Chứng chỉ X.509 là chứng chỉ số dùng tiêu chuẩn hạ tầng khóa công khai (PKI) X.509 quốc tế được chấp nhận rộng rãi để xác minh rằng một khóa công khai thuộc về danh tính người dùng, máy tính hoặc dịch vụ có trong chứng chỉ.
- **XML eXternal Entity** (XXE) - Một loại thực thể XML có thể truy cập nội dung cục bộ hoặc từ xa thông qua một định danh hệ thống được khai báo. Điều này có thể dẫn đến nhiều cuộc tấn công injection khác nhau.

---

<a id="phan-21"></a>

# Phụ lục B: Tài liệu tham khảo (References)

Các dự án OWASP sau đây nhiều khả năng hữu ích cho người dùng/đơn vị áp dụng tiêu chuẩn này:

## Các dự án cốt lõi của OWASP (OWASP Core Projects)

1. OWASP Top 10 Project: [https://owasp.org/www-project-top-ten/](https://owasp.org/www-project-top-ten/)
2. OWASP Web Security Testing Guide: [https://owasp.org/www-project-web-security-testing-guide/](https://owasp.org/www-project-web-security-testing-guide/)
3. OWASP Proactive Controls: [https://owasp.org/www-project-proactive-controls/](https://owasp.org/www-project-proactive-controls/)
4. OWASP Security Knowledge Framework: [https://owasp.org/www-project-security-knowledge-framework/](https://owasp.org/www-project-security-knowledge-framework/)
5. OWASP Software Assurance Maturity Model (SAMM): [https://owasp.org/www-project-samm/](https://owasp.org/www-project-samm/)

##  Dự án OWASP Cheat Sheet Series

[Dự án này](https://owasp.org/www-project-cheat-sheets/) có nhiều cheat sheet liên quan đến các chủ đề khác nhau trong ASVS.

Có một bản ánh xạ tới ASVS tại đây: [https://cheatsheetseries.owasp.org/cheatsheets/IndexASVS.html](https://cheatsheetseries.owasp.org/cheatsheets/IndexASVS.html)

## Các dự án liên quan đến bảo mật di động (Mobile Security)

1. OWASP Mobile Security Project: [https://owasp.org/www-project-mobile-security/](https://owasp.org/www-project-mobile-security/)
2. OWASP Mobile Top 10 Risks: [https://owasp.org/www-project-mobile-top-10/](https://owasp.org/www-project-mobile-top-10/)
3. OWASP Mobile Security Testing Guide and Mobile Application Security Verification Standard: [https://owasp.org/www-project-mobile-security-testing-guide/](https://owasp.org/www-project-mobile-security-testing-guide/)

## Các dự án OWASP liên quan đến Internet of Things

1. OWASP Internet of Things Project: [https://owasp.org/www-project-internet-of-things/](https://owasp.org/www-project-internet-of-things/)

## Các dự án OWASP về Serverless

1. OWASP Serverless Project: [https://owasp.org/www-project-serverless-top-10/](https://owasp.org/www-project-serverless-top-10/)

## Khác (Others)

Tương tự, các trang web sau đây nhiều khả năng hữu ích cho người dùng/đơn vị áp dụng tiêu chuẩn này

1. SecLists Github: [https://github.com/danielmiessler/SecLists](https://github.com/danielmiessler/SecLists)
2. MITRE Common Weakness Enumeration: [https://cwe.mitre.org/](https://cwe.mitre.org/)
3. PCI Security Standards Council: [https://www.pcisecuritystandards.org](https://www.pcisecuritystandards.org)
4. PCI Data Security Standard (DSS) v3.2.1 Requirements and Security Assessment Procedures: [https://www.pcisecuritystandards.org/documents/PCI_DSS_v3-2-1.pdf](https://www.pcisecuritystandards.org/documents/PCI_DSS_v3-2-1.pdf)
5. PCI Software Security Framework - Secure Software Requirements and Assessment Procedures: [https://www.pcisecuritystandards.org/documents/PCI-Secure-Software-Standard-v1_0.pdf](https://www.pcisecuritystandards.org/documents/PCI-Secure-Software-Standard-v1_0.pdf)
6. PCI Secure Software Lifecycle (Secure SLC) Requirements and Assessment Procedures: [https://www.pcisecuritystandards.org/documents/PCI-Secure-SLC-Standard-v1_0.pdf](https://www.pcisecuritystandards.org/documents/PCI-Secure-SLC-Standard-v1_0.pdf)

---

<a id="phan-22"></a>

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
