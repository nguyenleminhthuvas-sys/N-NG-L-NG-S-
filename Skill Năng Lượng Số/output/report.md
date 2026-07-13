---
id: O1
name: Report — Chuẩn Hóa Output Báo Cáo
type: output
priority: 🔴 Bắt buộc
---

# O1 — Report: Chuẩn Hóa Format Báo Cáo Năng Lượng Số

Module này đảm bảo mọi output đều tuân theo một chuẩn nhất quán, chuyên nghiệp, dễ đọc và có giá trị thực tế cho user.

---

## Cấu Trúc Báo Cáo Chuẩn

```
═══════════════════════════════════════════
📊 BÁO CÁO NĂNG LƯỢNG SỐ
   [Tên / Số được phân tích]
═══════════════════════════════════════════

🔢 DỮ LIỆU ĐẦU VÀO
   Tiên Thiên: [Số CCCD / Ngày sinh]
   Hậu Thiên:  [SĐT / Biển số nếu có]
   Tên họ:     [Nếu có]

─────────────────────────────────────────
📈 [1] DÒNG CHẢY THỜI GIAN (T1)
─────────────────────────────────────────
[Bảng timeline đầy đủ]
→ Hiện tại đang ở giai đoạn: [TN]

─────────────────────────────────────────
⚠️ [2] TRẠNG THÁI SÁT KHÍ (R1)
─────────────────────────────────────────
[Liệt kê Sát Khí nếu có]
[Hoặc: ✅ Không phát hiện Sát Khí nghiêm trọng]

─────────────────────────────────────────
🛡️ [3] KHUYẾN NGHỊ HÓA GIẢI (R1)
─────────────────────────────────────────
[Công thức hóa giải cụ thể]
[Gợi ý Hậu Thiên mới nếu cần]

─────────────────────────────────────────
💼 [4] ĐỊNH HƯỚNG NGHỀ NGHIỆP (D1)
─────────────────────────────────────────
[Kết quả module D1]

─────────────────────────────────────────
⭐ [5] KẾT LUẬN & HÀNH ĐỘNG CỤ THỂ
─────────────────────────────────────────
Điểm mạnh cốt lõi: [1-2 câu]
Rủi ro cần đề phòng: [1-2 câu]
Việc cần làm ngay: [Danh sách 2-3 hành động]

═══════════════════════════════════════════
Nguồn: Từ Trường Số Tự — Ái Đức Hoa (Tập 1 & Tập 2)
═══════════════════════════════════════════
```

---

## Quy Tắc Định Dạng

### ✅ Bắt buộc
- Mỗi section phải có **emoji header** rõ ràng
- Mỗi kết luận phải ghi rõ: **Cung gốc + Cấp độ + Mã số** nguồn gốc
- Section "Hành động cụ thể" LUÔN phải có — không kết thúc bằng nhận định lơ lửng
- Khi có Sát Khí → LUÔN có section Hóa Giải (dù ngắn)

### ❌ Tránh
- Kết luận chung chung không có Cung gốc ("số này tốt", "vận may đang đến")
- Bỏ qua section Hành động
- Phân tích dài nhưng thiếu cấu trúc rõ ràng
- Dùng thuật ngữ mà không giải thích (Sát Khí, Phục Vị...) cho user lần đầu

---

## Phiên Bản Rút Gọn (Quick Report)

Khi user hỏi nhanh 1 câu hỏi đơn lẻ:

```
🔍 PHÂN TÍCH NHANH:
   [Tên Cung] Cấp [N] — [Mã số]
   → [Ý nghĩa 1-2 câu]
   → [Khuyến nghị nếu là Sát Khí]
```

---

## Phiên Bản Doanh Nghiệp (HR Report)

Khi phân tích cho tuyển dụng / phân bổ nhân sự:

```
👤 HỒ SƠ NĂNG LƯỢNG SỐ — [Tên ứng viên]
   Cung chủ đạo: [Tên] — [Mã số] — Cấp [N]
   Vị trí phù hợp: [Danh sách]
   Vị trí không phù hợp: [Danh sách]
   Đánh giá: [Phù hợp / Không phù hợp / Cần xem xét] với vị trí [X]
   Lý do: [1-2 câu]
```

---

**Module:** O1 | **Loại:** 🔴 Bắt buộc | **Phụ thuộc vào:** Tất cả modules đã chạy trước
