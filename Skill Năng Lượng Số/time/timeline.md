---
id: T1
name: Timeline — Dòng Chảy Thời Gian
type: time
priority: 🔵 Mặc định
---

# T1 — Timeline: Dòng Chảy Thời Gian & Quy Luật 0 / 5

Module này biến dãy số thành một **bản đồ thời gian** — mỗi cặp số đại diện cho một giai đoạn vận mệnh cụ thể trong cuộc đời.

---

## Quy Luật Cốt Lõi

### 🔵 Quy Luật Số 0 — "Tàng Hình Sao Chép"

Số 0 **không có năng lượng độc lập**. Nó sao chép hoàn toàn năng lượng của số bên cạnh, nhân đôi cường độ lên.

| Cặp số gốc | Sau khi xử lý 0 | Cung | Cường độ |
|------------|----------------|------|----------|
| `09` | Tương đương `99` | Phục Vị | × 2 (rất ổn định, trì trệ) |
| `90` | Tương đương `99` | Phục Vị | × 2 |
| `08` | Tương đương `88` | Phục Vị | × 2 |
| `01` | Tương đương `11` | Phục Vị | × 2 |
| `06` | Tương đương `66` | Phục Vị | × 2 |

> **Lưu ý:** Phục Vị nhân đôi = kiên nhẫn cực độ, ổn định cứng nhắc, giai đoạn "giậm chân tại chỗ" nhưng không bị phá hủy.

---

### 🟠 Quy Luật Số 5 — "Bắc Cầu Kéo Dài"

Khi số 5 **nằm giữa** hai số (không phải đầu/cuối dãy), nó biến mất và **kéo dài** năng lượng của hai số hai bên thành một cặp mới.

**Công thức:** `[A] 5 [B]` → `[AB]` kéo dài một chu kỳ dài hơn bình thường

| Chuỗi gốc | Sau khi xử lý 5 | Kết quả |
|-----------|----------------|---------|
| `154` | 5 giữa 1 và 4 → `14` | Sinh Khí kéo dài cả thập kỷ |
| `253` | 5 giữa 2 và 3 → `23` | Họa Hại Cấp 4 kéo dài |
| `951` | 5 giữa 9 và 1 → `91` | Diên Niên Cấp 1 kéo dài |
| `356` | 5 giữa 3 và 6 (kéo `36`) | Ngũ Quỷ Cấp 3 kéo dài |

> **Lưu ý:** Số 5 ở đầu hoặc cuối dãy → **không áp dụng** quy luật bắc cầu, đọc như số bình thường.

---

## Cách Dựng Timeline

### Bước 1: Chuẩn hóa dãy số
- Loại bỏ dấu cách, dấu gạch ngang
- Giữ nguyên số 0 (xử lý theo quy luật)
- Đánh dấu các số 5 ở giữa dãy

### Bước 2: Xác định chu kỳ thời gian
- Mỗi cặp 2 số = **1 giai đoạn** (thường 5-10 năm tùy vào độ tuổi người xem)
- Đọc từ **trái sang phải** = từ quá khứ → hiện tại → tương lai
- Với số điện thoại 10 chữ số: ~9 giai đoạn

### Bước 3: Gán nhãn giai đoạn
```
T1 → T2 → T3 → ... → TN
```

| Giai đoạn | Độ tuổi | Cặp số | Cung | Cấp độ | Đánh giá |
|-----------|---------|--------|------|--------|----------|
| T1 | (từ 0-5 tuổi) | [số] | [Cung] | Cấp [N] | [mô tả tóm tắt] |
| T2 | (từ 6-10 tuổi) | [số] | [Cung] | Cấp [N] | [mô tả tóm tắt] |

### Bước 4: Xác định "hiện tại" đang ở đâu
- Hỏi hoặc suy luận từ tuổi / mốc sự kiện của user
- Đánh dấu `→ Hiện tại` cho giai đoạn đang sống

---

## Ví Dụ Thực Tế

**Số điện thoại:** `0914561797`

Xử lý: `09` `91` `14` `45` `56` `16` `17` `79` `97`
- `09` → Phục Vị (0 sao chép 9)
- `91` → Diên Niên Cấp 1
- `14` → Sinh Khí
- `45` → 5 ở cuối → đọc `45` → Cần tra bảng (45 không phải cặp chuẩn → Phục Vị biến thể)
- `56` → 5 ở đầu → đọc `56` → Ngũ Quỷ
- `16` → Lục Sát Cấp 1
- `17` → Họa Hại Cấp 1
- `79` → Ngũ Quỷ Cấp 2
- `97` → Ngũ Quỷ Cấp 2

**Timeline output:**
```
T1 (từ 0-5 tuổi): 09 (Phục Vị) — Giai đoạn ổn định, chậm, ít đột phá
T2 (từ 6-10 tuổi): 91 (Diên Niên Cấp 1) — Bùng phát lãnh đạo mạnh mẽ
T3 (từ 11-15 tuổi): 14 (Sinh Khí) — Quý nhân liên tục, may mắn tự nhiên
T4 (từ 16-20 tuổi): 45 → Phục Vị biến thể — Ổn định, tích lũy
T5 (từ 21-25 tuổi): 56 (Ngũ Quỷ) — Sáng tạo, biến động tâm lý ← Hiện tại
T6 (từ 26-30 tuổi): 16 (Lục Sát Cấp 1) — Đào hoa, quan hệ phức tạp
T7 (từ 31-35 tuổi): 17 (Họa Hại Cấp 1) — Sales bùng, nhưng dễ lời thị phi
T8 (từ 36-40 tuổi): 79 (Ngũ Quỷ Cấp 2) — Ý tưởng mạnh, cần hóa giải
T9 (từ 41-45 tuổi): 97 (Ngũ Quỷ Cấp 2) — Tiếp tục biến động sáng tạo
```

---

**Module:** T1 | **Loại:** 🔵 Mặc định | **Phụ thuộc vào:** C1, C2, I1 hoặc I2
