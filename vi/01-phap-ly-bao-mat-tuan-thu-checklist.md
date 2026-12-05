# Checklist Pháp lý, Bảo mật & Tuân thủ khi làm việc với FWD Hồng Kông

Nhãn: **[Quy định]** = bắt nguồn từ quy định/dữ kiện có nguồn; **[Best practice]** = khuyến nghị thực hành. Riêng GL14, GL20/CRAF và AML/CFT: chưa thu được nguồn gốc; kể cả mục gắn nhãn [Quy định] cũng chỉ là điểm cần Compliance đối chiếu, không phải nghĩa vụ đã xác minh. Chi tiết và nguồn xem [01-phap-ly-bao-mat-tuan-thu.md](01-phap-ly-bao-mat-tuan-thu.md).

## 1. Outsourcing (GL14)
- [ ] [Quy định] Xác nhận với FWD các dịch vụ đội mình cung cấp thuộc phạm vi GL14 và các yêu cầu kiểm soát đối tác áp dụng cho vendor (GL14).
- [ ] [Quy định] Lập và cập nhật danh sách nhà thầu phụ (subcontractor) tham gia dịch vụ, để FWD quản lý được (GL14).
- [ ] [Quy định] Có contingency plan cho dịch vụ cung cấp cho FWD và được FWD xác nhận (GL14).
- [ ] [Quy định] Đảm bảo hồ sơ, dữ liệu liên quan đến dịch vụ có thể cung cấp để IA tiếp cận kiểm toán khi được yêu cầu (GL14).

## 2. An ninh mạng (GL20 / CRAF)
- [ ] [Quy định] Liệt kê hệ thống, hạ tầng (on-premises và cloud) và quy trình hỗ trợ nghiệp vụ bảo hiểm thuộc phạm vi dự án (GL20).
- [ ] [Quy định] Đối chiếu các hệ thống/quy trình trên với yêu cầu GL20 cùng đội bảo mật của FWD.
- [ ] [Quy định] Xác nhận với FWD các yêu cầu CRAF áp dụng cho phần việc của vendor và ghi nhận kết quả đánh giá (CRAF).

## 3. Bảo vệ dữ liệu cá nhân (PDPO)
- [ ] [Quy định] Xác định các trường dữ liệu cá nhân dự án thu thập và lưu trữ, có mô tả mục đích (PDPO Cap. 486).
- [ ] [Quy định] Kiểm tra cơ chế đảm bảo tính chính xác của dữ liệu cá nhân được lưu trữ (PDPO).
- [ ] [Quy định] Kiểm tra biện pháp bảo vệ dữ liệu cá nhân trong lưu trữ và xử lý (PDPO).
- [ ] [Quy định] Xác nhận với FWD đầu mối làm việc với PCPD khi có sự cố liên quan dữ liệu cá nhân.

## 4. Hạ tầng trọng yếu (CIO)
- [ ] [Quy định] Hỏi FWD xem hệ thống dự án có thuộc hạ tầng trọng yếu theo CIO (hiệu lực từ 01/01/2026) hay không.
- [ ] [Quy định] Nếu có, đối chiếu phần việc của vendor với kế hoạch quản trị an ninh mạng và đánh giá rủi ro mà FWD phải thực hiện (CIO).

## 5. Kiểm tra AML/CFT (chưa xác minh vụ việc được nêu về FWD)

Đây là các điểm đề nghị Compliance rà soát, không phải kết luận thanh tra đã xác minh hoặc đối chiếu theo từng điều của Cap. 615.
- [ ] [Quy định] Rà soát logic xác minh người nộp phí bên thứ ba (third-party payor) trong luồng thu phí.
- [ ] [Quy định] Rà soát rule kiểm soát giao dịch nộp tiền mặt chia nhỏ (split cash).
- [ ] [Quy định] Kiểm tra thiết kế hệ thống để mọi giao dịch đáng ngờ đều sinh cảnh báo, không bị sót do lỗi thiết kế hệ thống.
- [ ] [Quy định] Kiểm tra dữ liệu sàng lọc PEP đầy đủ và được dùng trong screening.
- [ ] [Best practice] Viết integration test cho các trường hợp biên của rule xác minh người nộp tiền, split cash và alerting, gồm kịch bản alerting không được lỗi im lặng (silent failure).

## 6. Audit trail
- [ ] [Best practice] Mỗi bản ghi audit có đủ: người thực hiện, thời điểm, trạng thái trước/sau, lý do duyệt.
- [ ] [Best practice] Audit trail phủ các luồng onboarding, KYC/PEP screening, thu phí, thay đổi hợp đồng, chi trả.
- [ ] [Best practice] Audit trail bất biến (immutable): kiểm tra không có chức năng sửa/xoá bản ghi audit.

## 7. Dữ liệu test / PII
- [ ] [Best practice] Không có production PII (HKID, họ tên, thông tin thanh toán) trên DEV/UAT hoặc máy cá nhân.
- [ ] [Best practice] Dữ liệu test được áp dụng data masking/anonymization.
- [ ] [Best practice] Application log không chứa raw PII (kiểm tra bằng rà soát log mẫu).

## 8. Public AI / Shadow IT
- [ ] [Best practice] Không đưa mã nguồn, schema DB hoặc tài liệu nghiệp vụ FWD lên công cụ AI công cộng (liên quan GL14 và PDPO).
- [ ] [Best practice] Chỉ dùng công cụ AI đã được khách hàng phê duyệt; lưu bằng chứng phê duyệt.
- [ ] [Best practice] Không dùng công cụ/dịch vụ ngoài danh sách được phê duyệt (Shadow IT) cho công việc FWD.
