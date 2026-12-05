# Pháp lý, Bảo mật & Tuân thủ (Compliance & Security) khi làm việc với FWD Hồng Kông

**Phạm vi:** tài liệu tổng hợp các yêu cầu pháp lý, bảo mật và tuân thủ cần lưu ý khi làm việc với FWD Hồng Kông với vai trò vendor / đội kỹ thuật. Tài liệu chia thành hai phần: **FACT** (dữ kiện có nguồn) và **INFERENCE** (best practices suy ra từ dữ kiện, không phải quy định trực tiếp).

---

## Phần 1. Thông tin theo nguồn và phạm vi kiểm chứng

Mục 1.1, 1.2 và 1.5 trình bày theo mô tả đầu vào. Chưa đọc được hai PDF của IA hoặc hai bài về AML/CFT; chưa xác minh độc lập phạm vi yêu cầu GL14/GL20, ngày, số tiền hoặc bốn nhóm thiếu sót được nêu. Mục 1.3–1.4 dẫn các tài liệu bảo vệ dữ liệu đã thu thập.

### 1.1 Quản trị Outsourcing (GL14)
- Các công ty bảo hiểm được cấp phép tại Hồng Kông phải tuân thủ **Guideline on Outsourcing (GL14)** của Insurance Authority (IA).
- GL14 yêu cầu: kiểm soát chặt đối tác cung cấp dịch vụ; quản lý nhà thầu phụ; có kế hoạch dự phòng (contingency plan); đảm bảo IA có quyền tiếp cận kiểm toán đối với hồ sơ và dữ liệu liên quan.
- Nguồn: [GL14 (IA)](https://www.ia.org.hk/en/legislative_framework/files/GL14.pdf)

### 1.2 An ninh mạng (GL20 & CRAF)
- Các hệ thống, hạ tầng (cả on-premises và cloud) và quy trình hỗ trợ nghiệp vụ bảo hiểm tại Hồng Kông chịu sự điều chỉnh của **Guideline on Cybersecurity (GL20)** cùng khung đánh giá **Cyber Resilience Assessment Framework (CRAF)**.
- Nguồn: [GL20 (IA)](https://www.ia.org.hk/en/legislative_framework/files/GL20_Eng.pdf)

### 1.3 Bảo vệ dữ liệu cá nhân (PDPO)
- Việc thu thập, lưu trữ, đảm bảo tính chính xác và bảo vệ dữ liệu định danh cá nhân tuân thủ **Personal Data (Privacy) Ordinance (Cap. 486)**, do PCPD giám sát.
- Nguồn: [DLA Piper Data Protection - Hong Kong](https://www.dlapiperdataprotection.com/?t=law&c=HK); [EDB - Personal Data (Privacy) Ordinance note](https://www.edb.gov.hk/attachment/en/sch-admin/admin/about-sch/personal-data-ordinace-cap486-note/privacy.pdf)

### 1.4 Hạ tầng trọng yếu (CIO)
- **Protection of Critical Infrastructures (Computer Systems) Ordinance (CIO)** có hiệu lực đầy đủ từ ngày 01/01/2026.
- CIO áp đặt nghĩa vụ về kế hoạch quản trị an ninh mạng và đánh giá rủi ro cho các tổ chức vận hành hạ tầng trọng yếu tại Hồng Kông.
- Nguồn: [DLA Piper Data Protection - Hong Kong](https://www.dlapiperdataprotection.com/?t=law&c=HK)

### 1.5 Tiêu điểm thanh tra AML/CFT tại FWD (09/2026)
- Theo mô tả đầu vào, chưa có nguồn độc lập xác nhận: ngày 24/09/2026, IA phạt **FWD Life Insurance Company (Bermuda) Limited** số tiền **19,5 triệu HKD** theo **Anti-Money Laundering and Counter-Terrorist Financing Ordinance (Cap. 615)**.
- Bốn nhóm lỗ hổng:
  1. Xác minh người nộp phí bên thứ ba (third-party payor).
  2. Kiểm soát giao dịch nộp tiền mặt chia nhỏ (split cash).
  3. Lỗi thiết kế hệ thống làm sót hơn 100 cảnh báo giao dịch đáng ngờ.
  4. Thiếu sót dữ liệu sàng lọc PEP (Politically Exposed Persons).
- Nguồn: [DLA Piper - Hong Kong Insurance Authority enforcement in 2026](https://www.dlapiper.com/en/insights/publications/2026/10/hong-kong-insurance-authority-enforcement-in-2026); [Insurance Business - Hong Kong AML fine puts broker and insurer controls under scrutiny](https://www.insurancebusinessmag.com/asia/news/life-insurance/hong-kong-aml-fine-puts-broker-and-insurer-controls-under-scrutiny-591045.aspx)

---

## Phần 2. INFERENCE (Best practices bảo mật & tuân thủ khi làm việc với FWD HK)

> Các mục dưới đây là khuyến nghị thực hành, không phải trích dẫn trực tiếp từ quy định.

### 2.1 Thiết kế Audit Trail bất biến (Immutable)
- Mọi luồng nghiệp vụ trọng yếu (onboarding, KYC/PEP screening, thu phí, thay đổi hợp đồng, chi trả) phải ghi log đầy đủ: người thực hiện, thời điểm, trạng thái trước/sau và lý do duyệt, để phục vụ thanh tra của IA.

### 2.2 Siết chặt kiểm thử luồng AML/Payment
- Đề nghị Risk/Compliance rà soát ngưỡng xác minh người nộp tiền, phát hiện giao dịch chia nhỏ và cơ chế sinh cảnh báo, độc lập với vụ việc chưa được xác minh.
- Bắt buộc viết integration test cho các trường hợp biên và đảm bảo cơ chế alerting không bị lỗi im lặng (silent failure).

### 2.3 Không dùng dữ liệu thật ở môi trường phi sản xuất
- Tuyệt đối không copy production PII (HKID, họ tên, thông tin thanh toán) về DEV/UAT hoặc máy cá nhân.
- Bắt buộc áp dụng data masking/anonymization và không ghi raw PII vào application log.

### 2.4 Cấm Shadow IT / Public AI
- Không đưa mã nguồn, schema DB hoặc tài liệu nghiệp vụ của FWD lên các công cụ AI công cộng chưa được khách hàng phê duyệt, vì vi phạm quy định kiểm soát bên thứ ba theo GL14 và bảo mật dữ liệu theo PDPO.

---

## Nguồn tham khảo
1. [GL14 - Guideline on Outsourcing (IA)](https://www.ia.org.hk/en/legislative_framework/files/GL14.pdf)
2. [GL20 - Guideline on Cybersecurity (IA)](https://www.ia.org.hk/en/legislative_framework/files/GL20_Eng.pdf)
3. [DLA Piper Data Protection - Hong Kong](https://www.dlapiperdataprotection.com/?t=law&c=HK)
4. [EDB - Personal Data (Privacy) Ordinance (Cap. 486) note](https://www.edb.gov.hk/attachment/en/sch-admin/admin/about-sch/personal-data-ordinace-cap486-note/privacy.pdf)
5. [DLA Piper - Hong Kong Insurance Authority enforcement in 2026](https://www.dlapiper.com/en/insights/publications/2026/10/hong-kong-insurance-authority-enforcement-in-2026)
6. [Insurance Business - Hong Kong AML fine puts broker and insurer controls under scrutiny](https://www.insurancebusinessmag.com/asia/news/life-insurance/hong-kong-aml-fine-puts-broker-and-insurer-controls-under-scrutiny-591045.aspx)
