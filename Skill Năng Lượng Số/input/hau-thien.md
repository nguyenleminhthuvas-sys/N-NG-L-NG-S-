---
id: I2
name: Hậu Thiên — Phân Tích & Đề Xuất SĐT / Biển Số
type: input
priority: ⚪ Tùy chọn
---

# I2 — Hậu Thiên: Phân Tích & Đề Xuất SĐT / Biển Số

Module xử lý nguồn Hậu Thiên — số do người chủ động chọn, có thể điều chỉnh để hóa giải hoặc khuếch đại năng lượng.

---

## Hai Chế Độ Sử Dụng

| Chế độ | Khi nào | Nhiệm vụ |
|--------|---------|----------|
| **Phân tích** | User cung cấp SĐT/biển số hiện tại | Đọc năng lượng, phát hiện xung đột với Tiên Thiên |
| **Đề xuất** | User muốn chọn số mới | Thiết kế số phù hợp + chứa công thức hóa giải |

---

## Chế Độ 1: Phân Tích Số Hiện Tại

### Bước 1: Đọc dãy số Hậu Thiên
- Áp dụng đúng quy trình như I1 (tách cặp, xử lý 0 và 5, tra cung)

### Bước 2: So sánh với Tiên Thiên (nếu có)
- **Cùng chiều:** Cát tinh Hậu → khuếch đại Cát tinh Tiên = rất tốt
- **Hóa giải:** Cát tinh đúng vị trí áp Hung tinh = tốt
- **Xung đột:** Hung tinh Hậu nhân thêm Hung tinh Tiên = nguy hiểm
- **Trung tính:** Hậu Thiên không liên quan nhiều đến Tiên Thiên

### Bước 3: Đánh giá tổng thể
```
★★★★★ Xuất sắc — Hậu hóa giải + khuếch đại Tiên
★★★★☆ Tốt — Hậu có Cát tinh, ít Sát Khí
★★★☆☆ Trung bình — Hậu trung tính
★★☆☆☆ Kém — Hậu có Sát Khí nhẹ, trùng Tiên
★☆☆☆☆ Nguy hiểm — Hậu nhân đôi Sát Khí của Tiên
```

---

## Chế Độ 2: Đề Xuất Số Mới

### Nguyên Tắc Thiết Kế Hậu Thiên

**Quy tắc vàng:** Đuôi 4-6 chữ số cuối quan trọng nhất — đây là "chữ ký năng lượng" mà người ta nhớ và đọc.

**Ưu tiên thứ tự đặt công thức:**
1. Xác định Sát Khí Tiên Thiên cần hóa giải (từ R1)
2. Chọn công thức hóa giải phù hợp
3. Đặt công thức vào **đuôi** dãy số Hậu Thiên
4. Kiểm tra toàn bộ dãy mới không tạo Sát Khí mới
5. Tối ưu thêm: bổ sung Cát tinh nếu còn chỗ

### Ví Dụ Thiết Kế

**Yêu cầu:** Tiên Thiên có Tuyệt Mệnh Cấp 1 (mã `21`). Cần SĐT mới.

```
Công thức cần: [Tuyệt Mệnh] → [Thiên Y phía sau]
SĐT mới cần có: ...21...13 hoặc ...12...31

Gợi ý:
→ 0937 xxx 213  (21 rồi 13 — Thiên Y ngay sau)
→ 0909 xxx 131  (13...31 — Thiên Y kép, mạnh)
→ 0914 xxx 2131 (21→13→31 triple lock)
```

**Yêu cầu:** Tiên Thiên có Ngũ Quỷ Cấp 1 (mã `18`). Cần số biển xe mới.

```
Công thức cần: [SK 14] + [TY 13] + [DN 91] theo thứ tự
Biển số gợi ý:
→ 51H1-14913 (14→13 ở nhóm cuối)  
→ 51K1-41391 (41→39 → không lý tưởng → điều chỉnh)
→ 51G1-14191 (14→19→91 — đủ bộ ba theo thứ tự xấp xỉ)
```

---

## Checklist Kiểm Tra Hậu Thiên Mới

- [ ] Đuôi 4 số có chứa công thức hóa giải cần thiết?
- [ ] Dãy số mới có tạo ra Tuyệt Mệnh Cấp 1 không? (Nếu có → thiết kế lại)
- [ ] Dãy số mới có tạo ra Ngũ Quỷ Cấp 1 không? (Nếu có → thiết kế lại)
- [ ] Số có dễ nhớ, dễ đọc không? (Tiêu chí thực tế)
- [ ] Đã kiểm tra trùng với số Tiên Thiên chưa?

---

**Module:** I2 | **Loại:** ⚪ Tùy chọn | **Phụ thuộc vào:** C1, C2, R1 (để biết cần hóa giải gì)
