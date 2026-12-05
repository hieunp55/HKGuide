# Checklist 02. Kiến trúc & Công nghệ (FWD Hồng Kông)

Nhãn: **[Dựa trên dữ kiện]** là mục bám vào dữ kiện có nguồn trong `02-kien-truc-cong-nghe.md`. **[Best practice]** là khuyến nghị suy luận.

## Cloud-native & FinOps

- [ ] [Best practice] Mọi service chạy stateless: không lưu session/file cục bộ, kiểm chứng bằng việc restart hoặc scale instance mà không mất dữ liệu.
- [ ] [Best practice] Hạ tầng được định nghĩa bằng IaC và nằm trong repo; không có resource tạo tay ngoài code.
- [ ] [Best practice] Có metrics, logs, traces cho từng service và dashboard xem được.
- [ ] [Best practice] Đã ước tính và review chi phí log volume, cross-AZ traffic, query DB trước khi release.
- [ ] [Dựa trên dữ kiện] Thiết kế chạy trên AWS, phù hợp chiến lược Cloud-first và thỏa thuận 5 năm với AWS (05/2024).

## Idempotency & Resilience

- [ ] [Best practice] Mọi write API liên quan đến payment/policy nhận idempotency key; có test gọi lặp cùng key mà không double-charge.
- [ ] [Best practice] Có test retry không tạo duplicate policy.
- [ ] [Best practice] Mọi lời gọi ra ngoài có timeout được khai báo rõ.
- [ ] [Best practice] Các dependency quan trọng được bọc bằng circuit breaker, có test hành vi khi dependency lỗi.

## API contract & zero-downtime

- [ ] [Best practice] API có schema versioning; thay đổi không phá backward compatibility với các kênh agency, broker, bancassurance, digital.
- [ ] [Best practice] Contract testing chạy trong pipeline và pass trước khi deploy.
- [ ] [Best practice] Có kế hoạch deploy không downtime (ví dụ rollout từng phần, rollback được) và đã diễn tập.

## Đa ngôn ngữ & encoding

- [ ] [Best practice] DB, API và PDF generator dùng UTF-8; với MySQL/MariaDB dùng utf8mb4.
- [ ] [Best practice] Có test dữ liệu English, Traditional Chinese và Simplified Chinese đi hết luồng DB, API, PDF mà không vỡ ký tự.
- [ ] [Best practice] Có test ký tự đặc thù tiếng Quảng Đông/HKSCS.

## Governance Group vs Local / ARB

- [ ] [Best practice] Đã xác định đầu mối Group (kiến trúc, security, cloud) và Local BU (FWD HK, business) cho dự án.
- [ ] [Best practice] Thiết kế kỹ thuật được trình cả Local và Group sớm, có ghi nhận phản hồi.
- [ ] [Best practice] Lịch Architecture Review Board (ARB) được đưa vào kế hoạch, và kết quả ARB có trước giai đoạn gần go-live.

## Đồng bộ nền tảng AWS & Azure OpenAI

- [ ] [Dựa trên dữ kiện] Ứng dụng lõi (giao diện khách hàng, tài chính, đại lý) được thiết kế chạy trên AWS.
- [ ] [Dựa trên dữ kiện] Tính năng GenAI dùng Azure OpenAI Service, phù hợp thỏa thuận 4 năm với Microsoft (02/2024).
- [ ] [Best practice] Dịch vụ cloud/AI nằm ngoài AWS và Azure OpenAI chỉ dùng khi đã có xác nhận bằng văn bản từ Group.
