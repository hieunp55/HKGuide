# Danh mục kiểm tra: hệ quả kỹ thuật cho đội xây dựng cho FWD (Nhóm B)

Cơ sở: các bài trên lifeinsuranceinternational.com (trích đoạn) và các trang SCMP liên kết. [Từ nguồn] = được nêu trong các file đó. [Suy luận] = nhận định của chúng tôi, cần xác nhận với FWD.

- [ ] 1. Lấy AWS làm nền tảng lưu trữ cho các ứng dụng cốt lõi (giao diện khách hàng, tài chính, đại lý). [Từ nguồn]
- [ ] 2. Thiết kế theo hướng ưu tiên đám mây, không phụ thuộc vào trung tâm dữ liệu tại chỗ của FWD. [Từ nguồn]
- [ ] 3. Coi Azure OpenAI Service là hướng AI tạo sinh FWD đã chọn (hợp tác Microsoft bốn năm). [Từ nguồn]
- [ ] 3a. Copilot for Microsoft 365 được nêu trong hợp tác (lời Borden) nhưng không có trường hợp sử dụng hay phạm vi; xác nhận với FWD xem có ảnh hưởng công cụ hoặc xử lý dữ liệu của đội không. [Suy luận]
- [ ] 4. Dùng mạng riêng, giám sát và bảo mật của Azure cho khối lượng công việc AI tạo sinh. [Từ nguồn]
- [ ] 5. Không gọi trực tiếp endpoint OpenAI từ Hồng Kông: SCMP cho biết chúng chặn IP Hồng Kông, và Azure là đường truy cập các mô hình OpenAI như GPT-4. [Từ nguồn]
- [ ] 6. Giới hạn công việc AI tạo sinh trong các lĩnh vực FWD nêu: thu hút khách hàng, hiệu quả kênh và đại lý, bồi thường, dịch vụ khách hàng, tiếp thị, thẩm định. [Từ nguồn]
- [ ] 7. Lên kế hoạch tích hợp với các nền tảng sẵn có của FWD (Omne by FWD; trung tâm tài chính tập trung) và xin chi tiết giao diện. [Suy luận]
- [ ] 8. Hỏi FWD về data residency: vùng nào được phê duyệt, và dữ liệu Hồng Kông có được chuyển từ AWS sang Azure OpenAI không (các nguồn này không đề cập). [Suy luận]
- [ ] 9. Xác nhận với FWD liệu có cho phép nhà cung cấp AI tạo sinh khác ngoài Azure OpenAI không. [Suy luận]
- [ ] 10. Đối chiếu các điểm này với nguồn gốc của FWD (xem Nhóm A) và hướng dẫn riêng của FWD, vì các file này là trích đoạn thứ cấp. [Suy luận]
- [ ] 11. Không rút ra yêu cầu từ các mục IPO/bán cổ phần và Igloo/Democrance; đó là bối cảnh doanh nghiệp hoặc không liên quan. [Suy luận]
