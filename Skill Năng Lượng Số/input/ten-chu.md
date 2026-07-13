---
id: I3
name: Tên & Chữ — Phân Tích Nét Bút Họ Tên
type: input
priority: ⚪ Tùy chọn
---

# I3 — Tên & Chữ: Phân Tích Nét Bút Họ Tên

Module chuyển đổi **nét bút chữ Hán** trong họ và tên người thành dãy số → tra Cung năng lượng.

---

## Nguyên Lý

Mỗi chữ Hán trong tên người Việt có thể đếm được số nét bút viết theo lối chữ Hán truyền thống. Dãy số nét bút → Cung năng lượng → Phân tích vận mệnh từ góc độ tên tuổi.

---

## Quy Trình Đếm Nét Bút

### Bước 1: Xác định chữ Hán tương ứng
- Họ tên người Việt có gốc chữ Hán
- Ví dụ: Nguyễn Văn An → 阮 (Nguyễn) | 文 (Văn) | 安 (An)

### Bước 2: Đếm số nét viết
| Ví dụ chữ | Số nét |
|-----------|--------|
| 阮 (Nguyễn) | 14 nét |
| 文 (Văn) | 4 nét |
| 安 (An) | 6 nét |
| 黎 (Lê) | 18 nét |
| 明 (Minh) | 8 nét |
| 德 (Đức) | 15 nét |
| 大 (Đại) | 3 nét |

> **Lưu ý:** Đây là nét bút chữ Hán tiêu chuẩn, không phải nét bút chữ Quốc ngữ Latinh.

### Bước 3: Tạo dãy số từ nét bút
```
Nguyễn (14) - Văn (4) - An (6) → Dãy số: 14 4 6 → "1446"
```

### Bước 4: Áp dụng Quy luật 5 nếu có
```
"1446": 14 → Sinh Khí | 44 → Phục Vị | 46 → Họa Hại Cấp 3
```

### Bước 5: Xử lý đặc biệt — "Bỏ 5 bắc cầu"
Khi số nét = 15, 25, 35...:
```
Đức (15 nét) → Bỏ 5 → Xét như 1 (hoặc kết hợp với số bên cạnh)
Ví dụ: Họ 8 nét | Tên đệm 15 nét | Tên chính 3 nét
→ Dãy: 8-15-3 → Bỏ 5 bắc cầu → 8 + 13 (bắc cầu) + 3 → Thiên Y!
```

---

## Bảng Tra Nét Bút Nhanh (Phổ biến)

| Họ thường gặp | Chữ Hán | Nét |
|--------------|---------|-----|
| Nguyễn | 阮 | 14 |
| Trần | 陳 | 16 |
| Lê | 黎 | 18 |
| Phạm | 範 | 15 |
| Hoàng / Huỳnh | 黃 | 12 |
| Phan | 潘 | 15 |
| Vũ / Võ | 武 | 8 |
| Đặng | 鄧 | 19 |
| Bùi | 裴 | 14 |
| Đỗ | 杜 | 7 |
| Hồ | 胡 | 9 |
| Ngô | 吳 | 7 |
| Dương | 楊 | 13 |
| Lý | 李 | 7 |

| Chữ đệm/tên phổ biến | Chữ Hán | Nét |
|---------------------|---------|-----|
| Văn | 文 | 4 |
| Thị | 氏 | 4 |
| Minh | 明 | 8 |
| Anh | 英 | 9 |
| Đức | 德 | 15 |
| Hùng | 雄 | 12 |
| Linh | 靈 | 24 → hoặc 玲 8 |
| An | 安 | 6 |
| Bình | 平 | 5 |
| Phúc | 福 | 14 |
| Thành | 成 | 7 |
| Tuấn | 俊 | 9 |

---

## Output Chuẩn Module I3

```
✍️ PHÂN TÍCH TÊN HỌ:
   Họ tên: [Tên đầy đủ]
   
   [Họ] ([Chữ Hán]) = [N] nét
   [Tên đệm] ([Chữ Hán]) = [N] nét
   [Tên chính] ([Chữ Hán]) = [N] nét
   
   Dãy số nét bút: [N1]-[N2]-[N3]
   Sau xử lý số 5: [Dãy đã xử lý]
   
   Cung từ tên: [Cung] Cấp [N] — [Mã số]
   Ý nghĩa: [1-2 câu]
```

---

**Module:** I3 | **Loại:** ⚪ Tùy chọn | **Phụ thuộc vào:** C1, C2
