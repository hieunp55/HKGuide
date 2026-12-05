# Checklist: xử lý dữ liệu cá nhân cho một công ty bảo hiểm tại Hồng Kông (nhóm kỹ thuật / nhà cung cấp)

Nguồn: https://www.edb.gov.hk/attachment/en/sch-admin/admin/about-sch/personal-data-ordinace-cap486-note/privacy.pdf

> Lưu ý: nguồn là ghi chú của Cục Giáo dục (Education Bureau) viết cho nhà trường. Các mục được điều chỉnh sang việc xử lý dữ liệu nói chung của nhóm kỹ thuật hoặc nhà cung cấp làm việc cho công ty bảo hiểm. Tham chiếu theo Pháp lệnh Dữ liệu Cá nhân (Quyền riêng tư), Chương 486 (PDPO) như trích trong ghi chú đó: DPP = Nguyên tắc Bảo vệ Dữ liệu (Phụ lục 1), s. = điều, "para" = đoạn của ghi chú, "App." = phụ lục. Không phải tư vấn pháp lý.

## Thu thập (DPP1)
- [ ] Mọi trường dữ liệu cá nhân thu thập đều phục vụ một mục đích hợp pháp liên quan trực tiếp đến một chức năng hoặc hoạt động của doanh nghiệp. (DPP1(1)(a))
- [ ] Mỗi trường là cần thiết cho hoặc liên quan trực tiếp đến mục đích đó, đầy đủ nhưng không quá mức. Loại bỏ hoặc che các trường thừa. (DPP1(1)(b), (c))
- [ ] Dữ liệu được thu thập bằng phương tiện hợp pháp và công bằng. (DPP1(2))
- [ ] Biểu mẫu và API thông báo cho chủ thể dữ liệu việc cung cấp từng mục là bắt buộc hay tự nguyện, và hậu quả nếu không cung cấp các mục bắt buộc, vào hoặc trước khi thu thập. (DPP1(3)(a))
- [ ] Chủ thể dữ liệu được thông báo, vào hoặc trước khi thu thập, mục đích sử dụng và các nhóm người dữ liệu có thể được chuyển cho (ví dụ nhà cung cấp, tái bảo hiểm, cơ quan quản lý). (DPP1(3)(b)(i); App. IV Q4, Q9, Q10)
- [ ] Chủ thể dữ liệu được thông báo, vào hoặc trước lần sử dụng đầu tiên, về quyền yêu cầu truy cập và chỉnh sửa cùng tên và địa chỉ người nhận các yêu cầu đó. (DPP1(3)(b)(ii))
- [ ] Thông báo thu thập (trên biểu mẫu, màn hình, phiếu đính kèm, quầy) hiển thị rõ nơi thu thập dữ liệu và luôn chính xác, cập nhật. (DPP1(3); App. IV Q4)

## Chính xác và lưu giữ (DPP2, điều 26)
- [ ] Thực hiện các bước khả thi để giữ dữ liệu chính xác theo mục đích sử dụng. Trách nhiệm này thuộc bên sử dụng dữ liệu, không phải chủ thể dữ liệu, và các trường hay thay đổi (như địa chỉ) được làm mới thường xuyên hơn các trường ổn định. (DPP2(1)(a); App. IV Q12)
- [ ] Dữ liệu bị cho là không chính xác không được dùng cho mục đích đó cho đến khi sửa, hoặc bị xóa. (DPP2(1)(b))
- [ ] Khi biết một bản ghi đã tiết lộ là sai đáng kể, bên thứ ba nhận bản ghi được thông báo và được cung cấp các chi tiết cần thiết để sửa. (DPP2(1)(c))
- [ ] Có xác định thời hạn lưu giữ cho từng nhóm dữ liệu. Dữ liệu không được giữ lâu hơn mức cần cho mục đích và được xóa khi không còn cần, trừ khi luật cấm xóa hoặc lợi ích công cộng yêu cầu giữ. (DPP2(2); điều 26, para 24)

## Sử dụng và tiết lộ (DPP3)
- [ ] Dữ liệu chỉ được dùng cho mục đích đã nêu khi thu thập hoặc mục đích liên quan trực tiếp. Mọi việc dùng khác, kể cả phân tích mới hoặc chia sẻ với tổ chức khác, cần sự đồng ý theo quy định của chủ thể dữ liệu. (DPP3; App. IV Q9, Q10)
- [ ] Việc tiết lộ cho cơ quan chức năng hoặc bên thứ ba khác mà không có sự đồng ý chỉ dựa vào một miễn trừ áp dụng được, đã xác nhận bằng tư vấn pháp lý trước. (Phần VIII; App. II; App. IV Q3; para 3)

## Bảo mật và công khai (DPP4, DPP5)
- [ ] Biện pháp bảo mật tương xứng với loại dữ liệu và tác hại nếu dữ liệu bị truy cập, xử lý, xóa hoặc sử dụng trái phép hay ngẫu nhiên. (DPP4(a))
- [ ] Nơi lưu trữ, tính năng bảo mật của thiết bị, sự liêm chính và năng lực của nhân viên và nhà cung cấp được truy cập, và việc truyền dữ liệu an toàn đều được xử lý và có bằng chứng. (DPP4(b)-(e))
- [ ] Chính sách và thông lệ, các loại dữ liệu cá nhân đang giữ và các mục đích sử dụng chính được cung cấp cho bất kỳ ai khi có yêu cầu. (DPP5)

## Yêu cầu truy cập dữ liệu (DPP6, điều 18-21)
- [ ] Có quy trình tiếp nhận yêu cầu truy cập bằng văn bản (tiếng Trung hoặc tiếng Anh), đóng dấu ngày khi nhận và chuyển cho nhân sự phụ trách. Không xử lý yêu cầu bằng lời nói. (điều 19; para 6(a), (b))
- [ ] Danh tính của người yêu cầu, và thẩm quyền của người hành động thay chủ thể dữ liệu, được xác minh. Người được người đại diện hợp lệ ủy quyền lại không thể đưa ra yêu cầu, và chỉ được nhận bản sao dán kín với tư cách người đưa tin. (điều 18, điều 20; para 11(a); App. IV Q13)
- [ ] Với trẻ vị thành niên dưới 18 tuổi, xác nhận người yêu cầu là người có trách nhiệm làm cha mẹ. Cân nhắc sự phản đối của trẻ có năng lực đối với việc tiết lộ cho cha mẹ. (điều 18; App. IV Q1, Q2)
- [ ] Mỗi yêu cầu được trả lời trong 40 ngày. Nếu không thể hoàn toàn, thông báo bằng văn bản cho người yêu cầu trong 40 ngày kèm lý do, và hoàn tất yêu cầu ngay khi có thể một cách hợp lý. (điều 19; para 6(c))
- [ ] Bản sao thể hiện dữ liệu như đang giữ tại thời điểm yêu cầu. Không dừng xử lý thông thường. Mã và từ viết tắt được giải thích. Dùng hình thức (và ngôn ngữ, nếu có) được yêu cầu, hoặc thông báo bằng văn bản cho người yêu cầu rằng không khả thi. (DPP6(b)(iv); para 8-10)
- [ ] Mọi khoản phí cho bản sao truy cập chỉ ở mức chi phí sao chép không quá mức. Không thu phí khi xử lý hoặc từ chối yêu cầu chỉnh sửa. (DPP6(b)(ii); para 6(d); App. IV Q8)
- [ ] Yêu cầu truy cập bị từ chối khi không xác định được người yêu cầu, hoặc khi dữ liệu có dữ liệu cá nhân của cá nhân khác mà người đó chưa đồng ý. (điều 20; para 11)
- [ ] Trước khi cung cấp hoặc từ chối, dữ liệu được đối chiếu với các miễn trừ tại Phần VIII, kèm tư vấn pháp lý khi cần. (Phần VIII; para 3; App. II)
- [ ] Mọi việc từ chối đều do người chịu trách nhiệm cấp cao được chỉ định phê duyệt. Người yêu cầu nhận lý do bằng văn bản trong 40 ngày, kể cả tên và địa chỉ của bên sử dụng dữ liệu khác nếu bên đó kiểm soát dữ liệu. (điều 21; para 6(e), 13, 14; DPP6(c))

## Yêu cầu chỉnh sửa dữ liệu (điều 22-25)
- [ ] Yêu cầu chỉnh sửa theo cùng quy trình 40 ngày. Khi dữ liệu được xác định là không chính xác, sửa dữ liệu và cung cấp bản sao dữ liệu đã sửa. (điều 22, điều 23; para 15, 17)
- [ ] Các bên thứ ba đã nhận dữ liệu trong 12 tháng trước được gửi dữ liệu đã sửa và lý do bằng văn bản, trừ khi họ đã ngừng sử dụng. Bên thứ ba đã được báo rằng việc chỉnh sửa đang được xem xét sẽ được thông báo kết quả. (điều 23; para 16, 18; App. IV Q7)
- [ ] Yêu cầu chỉnh sửa bị từ chối được thông báo lý do bằng văn bản trong 40 ngày. Với ý kiến hoặc sự kiện không kiểm chứng được, ghi chú nội dung chỉnh sửa được yêu cầu và đính kèm vào dữ liệu. (DPP6(f); điều 24, điều 25; para 19-22)

## Hồ sơ (điều 27)
- [ ] Sổ ghi chép (log book) ghi mọi trường hợp từ chối yêu cầu truy cập hoặc chỉnh sửa kèm lý do. Các mục được lưu ít nhất 4 năm và có thể xuất trình để Ủy viên Quyền riêng tư kiểm tra. (điều 27; para 7, 23, 25; App. III)
