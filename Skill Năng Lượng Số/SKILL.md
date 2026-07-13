---
name: nang-luong-so
description: Orchestrator phân tích Năng lượng số (Numerology) theo mô hình Swarm. Phân tích request → tự thiết lập workflow → gọi đúng modules cần thiết. Kích hoạt khi có yêu cầu đọc vận mệnh từ dãy số (CCCD, SĐT, biển số, tên họ, ngày sinh). Nền tảng: Từ Trường Số Tự của Ái Đức Hoa (Tập 1 & Tập 2).
---

# Năng Lượng Số 3.0 — Swarm Orchestrator

Bộ não điều phối phân tích Năng lượng số chuyên nghiệp. Phân tích yêu cầu → tự lắp workflow → gọi đúng tổ hợp modules → xuất báo cáo nhất quán.

---

## Module Registry

| ID | Module | File | Loại | Kích hoạt khi |
|----|--------|------|------|---------------|
| C1 | Eight Cung | `core/eight-cung.md` | 🔴 Bắt buộc | LUÔN LUÔN — nền tảng 8 cung năng lượng |
| C2 | Strength Levels | `core/strength-levels.md` | 🔴 Bắt buộc | LUÔN LUÔN — 4 cấp độ Cường Nhược |
| I1 | Tiên Thiên | `input/tien-thien.md` | 🔵 Mặc định | Có CCCD, ngày sinh, số chứng minh |
| I2 | Hậu Thiên | `input/hau-thien.md` | ⚪ Tùy chọn | Có SĐT, biển số xe, mật khẩu ngân hàng cần phân tích/chọn |
| I3 | Tên & Chữ | `input/ten-chu.md` | ⚪ Tùy chọn | User yêu cầu phân tích họ tên hoặc đếm nét bút |
| T1 | Timeline | `time/timeline.md` | 🔵 Mặc định | Có dữ liệu đủ để dựng dòng chảy thời gian |
| R1 | Hóa Giải | `resolve/hoa-giai.md` | 🔴 Bắt buộc | LUÔN LUÔN — phải kiểm tra và khuyến nghị hóa giải Sát Khí |
| D1 | Định Hướng | `career/dinh-huong.md` | 🔵 Mặc định | Có yêu cầu về nghề nghiệp hoặc tuyển dụng nhân sự |
| O1 | Report | `output/report.md` | 🔴 Bắt buộc | LUÔN LUÔN — chuẩn hóa format output |
| Q1 | Fact-check | `quality/fact-check.md` | ⚪ Tùy chọn | Có số liệu, năm tháng, câu chuyện cụ thể cần đối chiếu |
| M1 | Upgrade | `meta/upgrade.md` | ⚪ Tùy chọn | Sau khi phân tích xong bài phức tạp — rút kinh nghiệm cải tiến |
| M2 | Case Audit | `meta/case-audit.md` | ⚪ Tùy chọn | Phân tích lại case cũ để rút ra pattern mới, DNA phân tích |

**Phân loại:**
- 🔴 **Bắt buộc:** Luôn load, không bỏ qua
- 🔵 **Mặc định:** Load trừ khi request cho thấy không cần
- ⚪ **Tùy chọn:** Chỉ load khi điều kiện khớp

---

## Phân Tích Request — 5 Câu Hỏi

Trước khi dispatch, trả lời 5 câu hỏi:

| # | Câu hỏi | Quyết định |
|---|---------|------------|
| 1 | User cung cấp loại số nào? (CCCD / SĐT / Biển số / Tên / Ngày sinh) | Load I1, I2, I3 tương ứng |
| 2 | Mục đích? (xem vận / chọn số / tuyển nhân sự / trấn trạch) | Ưu tiên T1, D1 hay R1? |
| 3 | Cần bao nhiêu chiều phân tích? (cá nhân / cặp đôi / doanh nghiệp) | Depth & scope? |
| 4 | Có yêu cầu gợi ý Hậu thiên không? (chọn SĐT, biển số mới) | Load I2 ở chế độ đề xuất |
| 5 | Có số liệu / mốc thời gian cụ thể cần kiểm chứng? | Load Q1 nếu cần |

---

## Dispatch Logic

```
Bước 1 (BẮT BUỘC): Load C1 + C2 + R1 + O1

Bước 2: Xác định nguồn dữ liệu đầu vào
├─ Có CCCD / ngày sinh?   → load I1 (Tiên Thiên)
├─ Có SĐT / biển số?     → load I2 (Hậu Thiên)
├─ Có yêu cầu tên họ?    → load I3 (Tên & Chữ)
└─ Thiếu dữ liệu?         → hỏi user trước khi tiếp tục

Bước 3: Dựng Timeline?
├─ Có đủ dữ liệu (I1/I2)?  → load T1 (Timeline) [mặc định]
└─ Chỉ hỏi 1 dãy đơn lẻ?  → có thể bỏ qua T1

Bước 4: Định hướng nghề nghiệp?
├─ Hỏi về nghề / nhân sự? → load D1 (Định Hướng) [mặc định]
└─ Câu hỏi không liên quan? → bỏ qua

Bước 5: Có cần kiểm chứng?
├─ Có mốc năm, sự kiện cụ thể?  → load Q1 (Fact-check)
└─ Phân tích thuần năng lượng?   → bỏ qua

Bước 6 (BẮT BUỘC): Chạy R1 → trả lời: có Sát Khí không? 
                            → Nếu có: khuyến nghị hóa giải

Bước 7 (SAU KHI PHÂN TÍCH): Chạy O1 — format output chuẩn
├─ Tiêu đề rõ từng phần
├─ Emoji section markers
└─ Kết luận & hành động cụ thể

Bước 8 (TÙY CHỌN): Chạy M1 sau case phức tạp → cải tiến skill
```

---

## Ràng Buộc Loại Trừ (Mutual Exclusion)

```
I1 + I2 → CÓ THỂ dùng cùng lúc (phân tích song song Tiên/Hậu thiên)
I1 + I3 → CÓ THỂ dùng cùng lúc (tên + ngày sinh)
I2 đơn độc (không có I1) → CHỈ phân tích Hậu thiên thuần túy, 
                            KHÔNG kết luận vận mệnh toàn diện
```

---

## Workflow Tự Lắp — Ví Dụ

| User nói | Workflow |
|----------|----------|
| "Xem số CCCD này cho tôi" | [C1+C2] → [I1] → [T1] → [R1] → [D1] → [O1] |
| "Chọn số điện thoại may mắn" | [C1+C2] → [I1] → [I2 đề xuất] → [R1] → [O1] |
| "Phân tích tên này có hợp không" | [C1+C2] → [I3] → [R1] → [O1] |
| "Tuyển nhân sự, xem số này làm vị trí nào" | [C1+C2] → [I1] → [D1] → [O1] |
| "Xem cả CCCD lẫn SĐT hiện tại có xung không" | [C1+C2] → [I1] → [I2] → [T1] → [R1] → [O1] |
| "Phân tích ngày sinh + chọn biển số xe mới" | [C1+C2] → [I1] → [I2 đề xuất] → [R1] → [O1] |
| "Xem cả CCCD, tên, SĐT — toàn diện" | [C1+C2] → [I1+I2+I3] → [T1] → [R1] → [D1] → [O1] |
| "Rà soát lại case vừa phân tích để cải tiến" | [M1] hoặc [M2] |

---

## Sơ Đồ Cấu Trúc

```
Skill Năng Lượng Số/
│
├── SKILL.md                     ← Bạn đang ở đây (Orchestrator)
│
├── core/                        ← NỀN TẢNG (bắt buộc mọi lúc)
│   ├── eight-cung.md            ← 8 Cung & ý nghĩa         [C1] 🔴
│   └── strength-levels.md       ← 4 cấp độ Cường Nhược     [C2] 🔴
│
├── input/                       ← ĐẦU VÀO (chọn theo loại số)
│   ├── tien-thien.md            ← CCCD / Ngày sinh          [I1] 🔵
│   ├── hau-thien.md             ← SĐT / Biển số             [I2] ⚪
│   └── ten-chu.md               ← Tên / Nét bút             [I3] ⚪
│
├── time/                        ← THỜI GIAN (mặc định)
│   └── timeline.md              ← Dòng chảy, quy luật 0/5  [T1] 🔵
│
├── resolve/                     ← HÓA GIẢI (bắt buộc)
│   └── hoa-giai.md              ← Khẩu quyết Trấn Trạch    [R1] 🔴
│
├── career/                      ← ĐỊNH HƯỚNG (mặc định)
│   └── dinh-huong.md            ← Nghề nghiệp & Nhân sự    [D1] 🔵
│
├── output/                      ← ĐẦU RA (bắt buộc)
│   └── report.md                ← Chuẩn báo cáo output     [O1] 🔴
│
├── quality/                     ← CHẤT LƯỢNG (tùy chọn)
│   └── fact-check.md            ← Kiểm chứng mốc thời gian [Q1] ⚪
│
└── meta/                        ← TỰ CẢI TIẾN
    ├── upgrade.md               ← Quy trình nâng cấp       [M1] ⚪
    └── case-audit.md            ← Phân tích case → DNA     [M2] ⚪
```

---

## Checklist Thực Hiện

Với mỗi request phân tích Năng lượng số:

- [ ] Phân tích request (5 câu hỏi)
- [ ] Xác định modules cần load từ registry
- [ ] **Load C1 + C2** ngay lập tức (BẮT BUỘC — nền tảng)
- [ ] Load modules Input (I1 / I2 / I3) theo dữ liệu user cung cấp
- [ ] Load T1 nếu cần dựng timeline
- [ ] Load D1 nếu có yêu cầu nghề nghiệp / nhân sự
- [ ] **Chạy R1** — kiểm tra Sát Khí và khuyến nghị hóa giải (BẮT BUỘC)
- [ ] **Chạy O1** — format output chuẩn (BẮT BUỘC)
- [ ] Verify: mỗi kết luận có ghi rõ Cung gốc + Cấp độ không?

---

## Lỗi Cần Tránh

**❌ Không nên:**
- Bỏ qua C1/C2/R1/O1 (bắt buộc mọi lúc)
- Kết luận vận mệnh toàn diện chỉ từ I2 (Hậu thiên đơn độc)
- Load tất cả modules cùng lúc (lãng phí token, gây nhiễu)
- Đưa ra nhận định không kèm Cung + Cấp độ nguồn gốc
- Phân tích mà không đề xuất hóa giải khi có Sát Khí

**✅ Nên:**
- Hỏi loại số trước nếu user không cung cấp đủ
- Load modules dần dần theo dispatch logic
- Mỗi kết luận → truy xuất rõ: Cung nào, Cấp mấy, từ dãy số nào
- Khi có Sát Khí → luôn kèm khuyến nghị hóa giải cụ thể (I2 đề xuất)
- Gọi M1 sau case phức tạp để cải tiến skill

---

**Version:** 3.0
**Vai trò:** Swarm Orchestrator
**Nền tảng:** Từ Trường Số Tự — Ái Đức Hoa (Tập 1 & Tập 2)
**Triết lý:** Phân tích → Tự lắp workflow → Gọi đúng modules → Hóa giải → Báo cáo nhất quán
