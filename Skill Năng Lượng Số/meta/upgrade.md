---
id: M1
name: Upgrade — Quy Trình Tự Cải Tiến Skill
type: meta
priority: ⚪ Tùy chọn
---

# M1 — Upgrade: Quy Trình Tự Cải Tiến Skill

Module này kích hoạt sau khi hoàn thành một case phức tạp. Mục tiêu: rút ra pattern mới, cải tiến framework, nâng cấp bảng tra.

---

## Khi Nào Kích Hoạt M1

- ✅ Case có nhiều nguồn dữ liệu kết hợp (I1 + I2 + I3)
- ✅ Phát hiện cặp số không chuẩn chưa có trong bảng
- ✅ Hóa giải đặc biệt phức tạp (nhiều lớp Sát Khí chồng nhau)
- ✅ User phản hồi kết quả để cập nhật độ chính xác

---

## Checklist Tự Rút Kinh Nghiệm

Sau mỗi case phức tạp, trả lời:

| # | Câu hỏi | Hành động nếu cần |
|---|---------|------------------|
| 1 | Có cặp số nào không tra được không? | Bổ sung vào bảng C1 |
| 2 | Quy luật 0/5 có ngoại lệ nào mới? | Cập nhật T1 |
| 3 | Công thức hóa giải có đủ không? | Bổ sung R1 |
| 4 | Nghề nghiệp nào chưa được liệt kê? | Cập nhật D1 |
| 5 | Format output có thiếu section nào? | Cập nhật O1 |
| 6 | Dispatch logic có cần bước mới? | Cập nhật SKILL.md |

---

## Template Ghi Chú Case Mới

```
## Case #[N] — [Ngày] — [Loại phân tích]

**Dữ liệu đầu vào:** [Mô tả ngắn, không ghi số thật]
**Modules đã dùng:** [Danh sách]
**Phát hiện mới:** [Điều gì bất ngờ hoặc phức tạp?]
**Giải pháp áp dụng:** [Cách xử lý]
**Cần cập nhật module:** [Module nào, cập nhật gì]
```

---

## Nguyên Tắc Nâng Cấp

1. **Chỉ thêm, không xóa** — Kiến thức hiện tại vẫn giữ nguyên, chỉ bổ sung
2. **Ghi nguồn** — Mọi bổ sung phải có nguồn (case thực tế hoặc sách)
3. **Test ngay** — Sau khi bổ sung → áp dụng lại case cũ để verify
4. **Version bump** — Sau khi cập nhật module nào → tăng version number ở module đó

---

**Module:** M1 | **Loại:** ⚪ Tùy chọn | **Phụ thuộc vào:** Tất cả modules (post-analysis)
