---
id: I1
name: Tiên Thiên — Phân Tích CCCD & Ngày Sinh
type: input
priority: 🔵 Mặc định
---

# I1 — Tiên Thiên: Phân Tích CCCD & Ngày Sinh

Module xử lý nguồn dữ liệu Tiên Thiên — số trời phú, không thể thay đổi, phản ánh bản chất gốc của con người.

---

## Nguồn Dữ Liệu Tiên Thiên

| Loại | Ví dụ | Cách đọc |
|------|-------|----------|
| Số CCCD / CMT | 079180003257 | Đọc toàn bộ 12 chữ số liên tiếp |
| Ngày tháng năm sinh | 18/06/1990 | Chuyển thành chuỗi: 18 → 6 → 1990 → `186` hoặc `618` |
| Ngày sinh rút gọn | 18 tháng 6 | Ghép → `618` → quét cặp: `61` (Lục Sát), `18` (Ngũ Quỷ) |

---

## Quy Trình Đọc CCCD

### Bước 1: Tách thành cặp 2 số (sliding window)
```
CCCD: 079180003257
Cặp: 07 | 79 | 91 | 18 | 80 | 00 | 03 | 32 | 25 | 57
```

### Bước 2: Áp dụng Quy luật 0 và 5 (từ T1)
- `07` → 0 sao chép 7 → tương đương `77` (Phục Vị)
- `80` → 0 sao chép 8 → tương đương `88` (Phục Vị)
- `00` → Phục Vị nhân đôi cực mạnh
- `03` → 0 sao chép 3 → tương đương `33` (Phục Vị)
- `25` → 5 không phải giữa → đọc bình thường `25` (kiểm tra không phải cặp chuẩn)

### Bước 3: Tra cung từng cặp
```
07 (=77) → Phục Vị
79       → Ngũ Quỷ Cấp 2
91       → Diên Niên Cấp 1
18       → Ngũ Quỷ Cấp 1 ⚠️ SÁT KHÍ NẶNG
80 (=88) → Phục Vị
00 (=nhân đôi) → Phục Vị x2
03 (=33) → Phục Vị
32       → Họa Hại Cấp 4
25       → [không chuẩn - xử lý riêng]
57       → [không chuẩn - xử lý riêng]
```

### Bước 4: Tổng hợp
- Cung xuất hiện nhiều nhất: Phục Vị (5 lần)
- Cung mạnh nhất: Diên Niên Cấp 1 (91)
- Sát Khí: Ngũ Quỷ Cấp 1 (18) + Ngũ Quỷ Cấp 2 (79) → Cần hóa giải gấp

---

## Quy Trình Đọc Ngày Sinh

### Cách 1: Ghép ngày + tháng
```
Sinh ngày 18 tháng 6 → dãy "618" hoặc "186"
Cặp từ "618": 61 (Lục Sát Cấp 1), 18 (Ngũ Quỷ Cấp 1)
Cặp từ "186": 18 (Ngũ Quỷ Cấp 1), 86 (không chuẩn → xem xét)
```

### Cách 2: Ghép đầy đủ ngày/tháng/năm
```
18/06/1990 → "18061990"
Cặp: 18 | 80 | 06 | 61 | 19 | 99 | 90
```

---

## Xử Lý Cặp Số Không Chuẩn

Một số cặp không có trong bảng 8 Cung chuẩn. Cách xử lý:
- `25`, `57`, `86`, `35`... → Tổng hai chữ số → xem xét Cung tổng
- Hoặc đọc từng chữ số đơn lẻ → xét bối cảnh xung quanh
- Ưu tiên đọc **cặp chuẩn** trước, bỏ qua cặp không chuẩn khi thống kê

---

**Module:** I1 | **Loại:** 🔵 Mặc định | **Phụ thuộc vào:** C1, C2, T1
