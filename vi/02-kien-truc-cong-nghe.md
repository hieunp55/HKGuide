# 02. Kiến trúc & Công nghệ (Tech & Engineering)

Tài liệu này dành cho đội kỹ thuật làm dự án cho FWD Hồng Kông. Nội dung tách thành hai phần: **FACT** (dữ kiện có nguồn công khai) và **INFERENCE** (best practices do phân tích logic suy ra, không phải dữ kiện từ nguồn). Checklist hành động đi kèm nằm ở file `02-kien-truc-cong-nghe-checklist.md`.

## 1. FACT (Dữ kiện đã kiểm chứng)

### 1.1 Cloud với AWS

- FWD Group theo đuổi chiến lược Cloud-first.
- Tháng 05/2024, FWD Group gia hạn thỏa thuận 5 năm với AWS để vận hành các ứng dụng lõi: giao diện khách hàng, tài chính, đại lý.
  - Nguồn: [FWD Group and AWS extend cloud technology collaboration with five-year agreement](https://www.fwd.com/en/newsroom/press-releases/FWD-Group-and-AWS-extend-cloud-technology-collaboration-with-five-year-agreement/)
  - Nguồn: [Life Insurance International: FWD cloud collaboration with AWS](https://www.lifeinsuranceinternational.com/news/fwd-cloud-collaboration-aws/)

### 1.2 GenAI với Microsoft Azure OpenAI

- Tháng 02/2024, FWD Group ký thỏa thuận 4 năm với Microsoft để triển khai GenAI thông qua Azure OpenAI Service.
  - Nguồn: [FWD Group partners with Microsoft to shape the future of AI-driven insurance experiences](https://www.fwd.com/en/newsroom/press-releases/FWD-Group-partners-with-Microsoft-to-shape-the-future-of-AI-driven-insurance-experiences/)
  - Nguồn: [Life Insurance International: FWD partnership with Microsoft](https://www.lifeinsuranceinternational.com/news/fwd-partnership-with-microsoft/)

## 2. INFERENCE (Best practices cho peer engineer)

Các mục dưới đây là phân tích logic, không phải dữ kiện đã công bố. Hãy xem là khuyến nghị và đối chiếu với yêu cầu thực tế của dự án.

### 2.1 Cloud-native & FinOps

- Build ứng dụng stateless, dùng IaC chuẩn, có observability đầy đủ (metrics/logs/traces).
- Chú ý chi phí cloud: log volume, cross-AZ traffic, query DB. Lý do suy luận: tổ chức cloud-first lớn thường kiểm soát budget kỹ (xem FACT 1.1).

### 2.2 Idempotency & Resilience (bắt buộc)

- Nghiệp vụ bảo hiểm/tài chính mà retry lỗi dễ gây double-charge hoặc duplicate policy.
- Mọi write API liên quan đến payment/policy phải có idempotency key, circuit breaker và timeout rõ ràng.

### 2.3 API contract & zero-downtime

- Hệ sinh thái đa kênh (agency, broker, bancassurance, digital) đòi hỏi backward compatibility.
- Áp dụng schema versioning và contract testing trước khi deploy.

### 2.4 Đa ngôn ngữ & bộ ký tự (Encoding)

- Thị trường HK dùng English và Traditional Chinese, thêm Simplified Chinese cho khách Mainland.
- DB, API và PDF generator bắt buộc dùng UTF-8 (utf8mb4 với MySQL/MariaDB) để không vỡ ký tự đặc thù tiếng Quảng Đông/HKSCS.

### 2.5 Governance hai lớp (Group vs Local) / ARB

- FWD có khối Group (nắm kiến trúc chuẩn, security, cloud) và Local BU (FWD HK nắm business).
- Thiết kế kỹ thuật phải align với cả hai bên sớm, để tránh tình huống Local duyệt nhưng Group Architecture Review Board (ARB) chặn lúc gần go-live.

### 2.6 Đồng bộ nền tảng AWS & Azure OpenAI

- Suy luận từ FACT 1.1 và 1.2: thiết kế nên bám hai nền tảng đã có thỏa thuận (AWS cho ứng dụng lõi, Azure OpenAI Service cho GenAI), thay vì chọn dịch vụ ngoài hai nền tảng này mà chưa được Group chấp thuận.

## 3. Nguồn tham khảo

1. [FWD Group and AWS extend cloud technology collaboration with five-year agreement](https://www.fwd.com/en/newsroom/press-releases/FWD-Group-and-AWS-extend-cloud-technology-collaboration-with-five-year-agreement/)
2. [Life Insurance International: FWD cloud collaboration with AWS](https://www.lifeinsuranceinternational.com/news/fwd-cloud-collaboration-aws/)
3. [FWD Group partners with Microsoft to shape the future of AI-driven insurance experiences](https://www.fwd.com/en/newsroom/press-releases/FWD-Group-partners-with-Microsoft-to-shape-the-future-of-AI-driven-insurance-experiences/)
4. [Life Insurance International: FWD partnership with Microsoft](https://www.lifeinsuranceinternational.com/news/fwd-partnership-with-microsoft/)
