# Danh mục kiểm tra: hệ quả kỹ thuật cho đội xây dựng cho FWD (Nhóm A)

Cơ sở: thông cáo báo chí của FWD (AWS, 2024-05-22; Microsoft, 2024-02-26). [Từ nguồn] = được nêu trong thông cáo. [Suy luận] = nhận định của chúng tôi, cần xác nhận với FWD.

- [ ] 1. Lấy AWS làm nền tảng lưu trữ mặc định; AWS là nhà cung cấp đám mây chiến lược của FWD và lưu trữ các ứng dụng cốt lõi. [Từ nguồn]
- [ ] 2. Lên kế hoạch tích hợp với các ứng dụng cốt lõi của FWD chạy trên AWS (tài chính, giao diện khách hàng, giao diện đại lý bảo hiểm). [Từ nguồn]
- [ ] 3. Thiết kế theo hướng ưu tiên đám mây; không phụ thuộc vào trung tâm dữ liệu tại chỗ mà FWD đang rời bỏ. [Từ nguồn]
- [ ] 4. Coi Azure OpenAI Service là hướng AI tạo sinh được FWD nêu; không lên kế hoạch dùng nhà cung cấp LLM khác khi chưa có FWD chấp thuận. [Suy luận]
- [ ] 5. Với khối lượng công việc AI tạo sinh, dùng mạng riêng, giám sát và bảo mật của Azure mà FWD kỳ vọng hưởng lợi. [Từ nguồn]
- [ ] 6. Giới hạn phạm vi tính năng AI tạo sinh trong các lĩnh vực FWD nêu: thu hút khách hàng, tiếp thị, hiệu quả kênh và đại lý, thẩm định, bồi thường, dịch vụ khách hàng. [Từ nguồn]
- [ ] 7. Xây dựng AI tạo sinh "một cách hiệu quả, hiệu lực và có trách nhiệm": bổ sung giám sát của con người, ghi log và các điểm quản trị mô hình. [Suy luận]
- [ ] 8. Hỏi FWD vùng AWS và vùng Azure nào được phê duyệt, và dữ liệu khách hàng Hồng Kông có phải lưu tại Hồng Kông không (thông cáo không nêu data residency). [Suy luận]
- [ ] 9. Hỏi FWD có được gửi dữ liệu lưu trên AWS sang Azure OpenAI Service không (luồng dữ liệu liên đám mây, đường mạng, quy trình phê duyệt). [Suy luận]
- [ ] 10. Kiểm tra đội có được dùng Copilot for Microsoft 365 hay phải theo chính sách công cụ của FWD; FWD là đơn vị sớm áp dụng. [Suy luận]
- [ ] 11. Tái sử dụng các nền tảng sẵn có của FWD khi phù hợp (Omne by FWD tự phục vụ và bồi thường; trung tâm tài chính tập trung) và xin tài liệu giao diện. [Suy luận]
- [ ] 12. Xác nhận với FWD các giả định về thời hạn hợp đồng (AWS năm năm, Microsoft bốn năm, công bố 2024) trước khi dựa vào chúng trong thiết kế dài hạn. [Suy luận]
