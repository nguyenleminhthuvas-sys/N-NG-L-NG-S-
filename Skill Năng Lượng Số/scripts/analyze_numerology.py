import re

# ============================================================
# BẢNG ÁNH XẠ 64 CẶP SỐ → 8 CUNG (Nguyên bản Ái Đức Hoa)
# ============================================================
MAPPING = {
    # Phục Vị (Mộc) - Nhẫn nại, chờ đợi, bảo thủ, trầm ổn
    "11": ("Phục Vị", "Mộc", 1), "22": ("Phục Vị", "Mộc", 1), "33": ("Phục Vị", "Mộc", 4), "44": ("Phục Vị", "Mộc", 4),
    "66": ("Phục Vị", "Mộc", 3), "77": ("Phục Vị", "Mộc", 3), "88": ("Phục Vị", "Mộc", 2), "99": ("Phục Vị", "Mộc", 2),
    # Tuyệt Mệnh (Kim) - Đại khởi hoặc đại lạc, liều lĩnh, dễ kiện tụng
    "12": ("Tuyệt Mệnh", "Kim", 1), "21": ("Tuyệt Mệnh", "Kim", 1), "37": ("Tuyệt Mệnh", "Kim", 3), "73": ("Tuyệt Mệnh", "Kim", 2),
    "48": ("Tuyệt Mệnh", "Kim", 4), "84": ("Tuyệt Mệnh", "Kim", 4), "69": ("Tuyệt Mệnh", "Kim", 2), "96": ("Tuyệt Mệnh", "Kim", 2),
    # Thiên Y (Thổ) - Tài phú, thiên tài, có thể giải thích là đột phá trí thông minh
    "13": ("Thiên Y", "Thổ", 1), "31": ("Thiên Y", "Thổ", 1), "27": ("Thiên Y", "Thổ", 4), "72": ("Thiên Y", "Thổ", 4),
    "49": ("Thiên Y", "Thổ", 3), "94": ("Thiên Y", "Thổ", 3), "68": ("Thiên Y", "Thổ", 2), "86": ("Thiên Y", "Thổ", 2),
    # Sinh Khí (Mộc) - Quý nhân, cơ hội chuyển ngoặt, may mắn
    "14": ("Sinh Khí", "Mộc", 1), "41": ("Sinh Khí", "Mộc", 1), "28": ("Sinh Khí", "Mộc", 4), "82": ("Sinh Khí", "Mộc", 4),
    "39": ("Sinh Khí", "Mộc", 3), "93": ("Sinh Khí", "Mộc", 3), "67": ("Sinh Khí", "Mộc", 2), "76": ("Sinh Khí", "Mộc", 2),
    # Lục Sát (Thủy) - Quan hệ con người không tốt, tình cảm trắc trở
    "16": ("Lục Sát", "Thủy", 1), "61": ("Lục Sát", "Thủy", 1), "29": ("Lục Sát", "Thủy", 4), "92": ("Lục Sát", "Thủy", 4),
    "38": ("Lục Sát", "Thủy", 3), "83": ("Lục Sát", "Thủy", 3), "47": ("Lục Sát", "Thủy", 2), "74": ("Lục Sát", "Thủy", 2),
    # Họa Hại (Thổ) - Thường đau bệnh, tranh chấp khẩu thiệt
    "17": ("Họa Hại", "Thổ", 1), "71": ("Họa Hại", "Thổ", 1), "23": ("Họa Hại", "Thổ", 4), "32": ("Họa Hại", "Thổ", 4),
    "46": ("Họa Hại", "Thổ", 3), "64": ("Họa Hại", "Thổ", 3), "89": ("Họa Hại", "Thổ", 2), "98": ("Họa Hại", "Thổ", 2),
    # Ngũ Quỷ (Hỏa) - Âm nhu, khó nắm bắt, biến hóa, không theo quỹ đạo
    "18": ("Ngũ Quỷ", "Hỏa", 1), "81": ("Ngũ Quỷ", "Hỏa", 1), "24": ("Ngũ Quỷ", "Hỏa", 4), "42": ("Ngũ Quỷ", "Hỏa", 4),
    "36": ("Ngũ Quỷ", "Hỏa", 3), "63": ("Ngũ Quỷ", "Hỏa", 3), "79": ("Ngũ Quỷ", "Hỏa", 2), "97": ("Ngũ Quỷ", "Hỏa", 2),
    # Diên Niên (Kim) - Sức sống cực mạnh, độc nhất một phương, lãnh đạo
    "19": ("Diên Niên", "Kim", 1), "91": ("Diên Niên", "Kim", 1), "26": ("Diên Niên", "Kim", 4), "62": ("Diên Niên", "Kim", 4),
    "34": ("Diên Niên", "Kim", 3), "43": ("Diên Niên", "Kim", 3), "78": ("Diên Niên", "Kim", 2), "87": ("Diên Niên", "Kim", 2),
}

# ============================================================
# NGHỀ NGHIỆP THEO TỪNG CẶP SỐ (Ái Đức Hoa Quyển 2)
# Format: "cặp_số": ("Cung [Cường/Nhược]", "Nghề nghiệp đặc trưng")
# ============================================================
CAREER_DETAILS = {
    # Phục Vị - Nhẫn nại, hầm tài, chờ đợi, bảo thủ cao
    "11": ("Phục Vị [Mạnh 1]", "Quân nhân, khoa học gia, công chức cấp cao. Bùng phát tiềm năng lớn nhất khi gặp Cát Tinh."),
    "22": ("Phục Vị [Mạnh 1]", "Tương tự 11. Nhà khoa học, giảng viên đại học, nghiên cứu sinh cao cấp."),
    "88": ("Phục Vị [Mạnh 2]", "Nghiên cứu sinh, chứng minh, sáng tạo. Thích hợp công việc đòi hỏi tính xác nhận, kiểm chứng."),
    "99": ("Phục Vị [Mạnh 2]", "Sáng tạo, chứng minh. Chờ đợi phê duyệt thách thức hơn 11/22."),
    "33": ("Phục Vị [TB]", "Hành chính, nhân viên văn phòng, dịch vụ ăn uống nhỏ."),
    "44": ("Phục Vị [TB]", "Hậu cần, kế toán, quản lý hành chính trung cấp."),
    "66": ("Phục Vị [Yếu]", "Dịch vụ, phục vụ, bán lẻ, mở hàng ăn nhỏ."),
    "77": ("Phục Vị [Yếu]", "Dịch vụ, hành chính cấp thấp."),
    # Tuyệt Mệnh - Đại khởi đại lạc, liều lĩnh, không ai ngăn nổi
    "21": ("Tuyệt Mệnh [Mạnh 1]", "Chiến lược gia, quân sư, quản trị chiến lược. Một khi quyết tâm không ai cản được."),
    "12": ("Tuyệt Mệnh [Mạnh 1]", "Tương tự 21. Thành công chấn động nhất khi bão phát. Rủi ro kiện tụng cao."),
    "96": ("Tuyệt Mệnh [Mạnh 2]", "Bí thư, triển khai chiến lược, nhạy cảm mâu thuẫn. Cần điều chỉnh hậu thiên."),
    "69": ("Tuyệt Mệnh [Mạnh 2]", "Tương tự 96. Bất an nội tâm cao, tiếp cận mơ hồ."),
    "84": ("Tuyệt Mệnh [TB]", "Đầu tư bất động sản, công ty xuất bản/truyền thông. Rủi ro cao."),
    "48": ("Tuyệt Mệnh [TB]", "Tài chính mạo hiểm, sáng tạo quảng cáo chiến lược."),
    "73": ("Tuyệt Mệnh [Yếu]", "Mâu thuẫn nội tâm mạnh, cần hậu thiên Thiên Y hoá giải."),
    "37": ("Tuyệt Mệnh [Yếu]", "Tương tự 73. Khủng hoảng tài chính nếu không điều chỉnh."),
    # Thiên Y - Tài phú, đầu tư, trí tuệ, tài chính
    "13": ("Thiên Y [Mạnh 1]", "Nhà đầu tư tiền tệ, bác sĩ, ban giám đốc tài chính. Xuất phát danh gia vọng tộc."),
    "31": ("Thiên Y [Mạnh 1]", "Tương tự 13. Điều kiện tốt ngay từ đầu, thu hút tài nguyên tự nhiên."),
    "68": ("Thiên Y [Mạnh 2]", "Tài chính ngân hàng, bất động sản, đầu tư tài sản dài hạn."),
    "86": ("Thiên Y [Mạnh 2]", "Tương tự 68. Giỏi thu hút nguồn vốn đầu tư."),
    "49": ("Thiên Y [TB]", "Làm tài sản từ trung hạn. Hoá giải Tuyệt Mệnh mạnh (ví dụ bác sĩ trong sách)."),
    "94": ("Thiên Y [TB]", "Quản lý tài vụ, kế toán trưởng, CFO trung cấp."),
    "27": ("Thiên Y [Yếu]", "Tư vấn tài chính, hỗ trợ đầu tư, broker."),
    "72": ("Thiên Y [Yếu]", "Ngân hàng nhỏ, tài chính cá nhân, bảo hiểm tài sản."),
    # Sinh Khí - Quý nhân, cơ hội, khởi đầu mới, cao thủ quan hệ
    "14": ("Sinh Khí [Mạnh 1]", "Chính khách, CEO, nhân vật thuyết phục. Dễ bước vào tầng lớp thượng lưu."),
    "41": ("Sinh Khí [Mạnh 1]", "Tương tự 14. Tầm nhìn xa, bao dung. Mô hình danh gia vọng tộc."),
    "67": ("Sinh Khí [Mạnh 2]", "Tâm linh, giáo dục nhạy cảm, cảm ứng chỉ dẫn. Giác quan thứ 6 mạnh."),
    "76": ("Sinh Khí [Mạnh 2]", "Tương tự 67. Công việc liên quan tâm linh, giáo dục, hòa giải tâm thần."),
    "39": ("Sinh Khí [Mạnh 3]", "An ninh, bảo an, quản lý tài sản nhỏ, đầu tư định kỳ tích luỹ."),
    "93": ("Sinh Khí [Mạnh 3]", "Tương tự 39. Hay tìm lại được những gì đã mất."),
    "28": ("Sinh Khí [Yếu]", "Lạc quan hài hước, vào đời nhờ nhạng nhưng vây quân dễ phân tán."),
    "82": ("Sinh Khí [Yếu]", "Có thể tìm lại tài sản/đồ vật đã mất. Đầu tư hợp tác nhỏ phù hợp hơn lớn."),
    # Lục Sát - Quan hệ phức tạp, sức hấp dẫn bẩm sinh, dễ gây thị phi
    "61": ("Lục Sát [Mạnh 1]", "Quan hệ công chúng, bất động sản, xe cộ, trung gian đánh giá. KHÔNG phù hợp chứng khoán."),
    "16": ("Lục Sát [Mạnh 1]", "Tương tự 61. Bất động sản, đại lý xe hơi. Không phù hợp chứng khoán."),
    "47": ("Lục Sát [Mạnh 2]", "Phân tích tâm lý, nhà văn tiểu thuyết tâm lý, quan sát nội tâm sâu sắc."),
    "74": ("Lục Sát [Mạnh 2]", "Tương tự 47. Bạn tâm giao xuất sắc sau khi quen thân."),
    "38": ("Lục Sát [TB]", "Phục trang, thẩm mỹ, mỹ phẩm, giám định nghệ thuật, thời trang."),
    "83": ("Lục Sát [TB]", "Tương tự 38. Đặc biệt lưu ý quan hệ nữ giới (dễ bị phụ nữ đố kỵ)."),
    "29": ("Lục Sát [Yếu]", "Quảng cáo truyền thông, hòa giải mâu thuẫn. Dễ bị cuốn vào thị phi."),
    "92": ("Lục Sát [Yếu]", "Tương tự 29. Dễ bị cuốn vào chuyện người khác, tiền bạc mơ hồ."),
    # Họa Hại - Tài ăn nói, thuyết phục, ngoại giao
    "71": ("Họa Hại [Mạnh 1]", "Luật sư, MC, phát thanh viên, diễn giả hàng đầu."),
    "17": ("Họa Hại [Mạnh 1]", "Tương tự 71. Nhân viên bán hàng siêu cấp, thuyết phục người lạ lần đầu."),
    "89": ("Họa Hại [Mạnh 2]", "Bán hàng bất kỳ ngành nào, tài thuyết phục nước đầu tiên rất mạnh."),
    "98": ("Họa Hại [Mạnh 2]", "Tương tự 89. Giỏi tạo thiện cảm tức thì với người lạ."),
    "46": ("Họa Hại [TB]", "Miệng lưỡi nước đỡ, ngoại giao giỏi, ca sĩ, diễn viên. Cẩn thận nói dại."),
    "64": ("Họa Hại [TB]", "Tương tự 46. Ca sĩ, diễn viên, ngoại giao viên."),
    "23": ("Họa Hại [Yếu]", "Giảng dạy, tư vấn, tranh luận học thuật."),
    "32": ("Họa Hại [Yếu]", "Nhiều lời dị nghị, tranh chấp miệng tiếng. Cần thêm Sinh Khí để hoá giải."),
    # Ngũ Quỷ - Biến hóa, suy đoán, truyền thông, mạng xã hội
    "81": ("Ngũ Quỷ [Mạnh 1]", "Studio truyền thông, môi giới/quản lý nghệ sĩ, lập kế hoạch sự kiện lớn."),
    "18": ("Ngũ Quỷ [Mạnh 1]", "Tương tự 81. Biến hóa lõi lõm. Khó đoán trước hành động."),
    "79": ("Ngũ Quỷ [Mạnh 2]", "Truyền thông sáng tạo, lập trình âm thầm, âm nhạc, nghệ thuật."),
    "97": ("Ngũ Quỷ [Mạnh 2]", "Tương tự 79."),
    "36": ("Ngũ Quỷ [TB]", "Giải trí, diễn xuất. Sự nghiệp bật/tắt đột ngột."),
    "63": ("Ngũ Quỷ [TB]", "Tương tự 36. Biến hoá chưa đoán được."),
    "24": ("Ngũ Quỷ [Yếu]", "Nghề mơ hồ, cần chỉ dẫn hướng rõ ràng từ người thầy."),
    "42": ("Ngũ Quỷ [Yếu]", "Tương tự 24."),
    # Diên Niên - Lãnh đạo, quyền lực, bá chủ một phương
    "91": ("Diên Niên [Mạnh 1]", "CEO, Chủ tịch tập đoàn. Xây dựng sự nghiệp quy mô lớn ngay từ bước đầu."),
    "19": ("Diên Niên [Mạnh 1]", "Tương tự 91. Nhân vật đại diện nổi bật cấp địa phương/quốc gia."),
    "87": ("Diên Niên [Mạnh 2]", "Tổng giám đốc, chủ quản cấp 1. Không chịu thua. Chú ý Tuyệt Mệnh theo sau."),
    "78": ("Diên Niên [Mạnh 2]", "Tương tự 87. Dễ gây hiểu lầm vì quá mạnh mẽ và cường thế."),
    "43": ("Diên Niên [TB]", "Chủ quản bộ cục quan trọng. Nên từng bước mở rộng quy mô kinh doanh."),
    "34": ("Diên Niên [TB]", "Tương tự 43."),
    "62": ("Diên Niên [Yếu]", "Phó chủ quản. Sự nghiệp bắt đầu nhỏ, mở rộng dần dần mới phù hợp."),
    "26": ("Diên Niên [Yếu]", "Tương tự 62. Tốt ở vị trí phó lãnh đạo, kéo dài năm tháng mới lên đỉnh."),
}

# Hóa Giải Hậu Thiên (Ái Đức Hoa Q2 — Quy tắc nạp năng lượng bù trừ)
MITIGATION_GUIDE = {
    "Tuyệt Mệnh": "→ Bổ sung Thiên Y hậu thiên (số điện thoại, biển số xe, mật khẩu). Thiên Y hoá giải kiện tụng & tài chính Tuyệt Mệnh.",
    "Họa Hại": "→ Bổ sung Sinh Khí hậu thiên: Tìm quý nhân, cơ hội mới để tẩy rửa tranh chấp miệng tiếng.",
    "Lục Sát": "→ Bổ sung Diên Niên hậu thiên: Kết nối người lãnh đạo biến quan hệ phức tạp thành động lực phát triển.",
    "Ngũ Quỷ": "→ Bổ sung Sinh Khí + Diên Niên hậu thiên: Tránh biến động bất ngờ, nhẫn thời cơ.",
    "Phục Vị": "→ Chủ động bổ sung Sinh Khí, Thiên Y, Diên Niên hậu thiên. Phục Vị là sự hầm tài trước khi khai hoa kết quả.",
}

# ============================================================
# SỨC KHỎE — CHỈ 5 CUNG XẤU (Ái Đức Hoa, trang 212-220)
# 3 cung tốt (Thiên Y, Sinh Khí, Diên Niên) là cung chữa bệnh
# ============================================================
HEALTH_ISSUES = {
    "Phục Vị": {
        "base": "Tim mạch (hồi hộp, lo âu thần kinh)",
        "combos": {
            "Tuyệt Mệnh": "⚠️ [NGUY HIỂM] Phục Vị + Tuyệt Mệnh tiếp liền: Nguy cơ TỬ VONG ĐỘT NGỘT rất cao!",
            "Ngũ Quỷ": "⚠️ Phục Vị + Ngũ Quỷ: Bệnh thần kinh khó chữa, âm ỉ không rõ nguyên nhân."
        }
    },
    "Họa Hại": {
        "base": "Não bộ, hệ thần kinh, bệnh mãn tính",
        "combos": {
            "Lục Sát": "⚠️ Họa Hại + Lục Sát: Bệnh kéo dài hoặc phát triển nhanh hơn bình thường.",
            "Ngũ Quỷ": "⚠️ Họa Hại + Ngũ Quỷ: Bệnh thần kinh/não bộ rất khó điều trị!"
        }
    },
    "Lục Sát": {
        "base": "Lách, ruột (hệ tiêu hóa)",
        "combos": {
            "Tuyệt Mệnh": "⚠️ Lục Sát + Tuyệt Mệnh: Thêm nguy cơ bệnh da liễu và khí quản.",
            "Ngũ Quỷ": "⚠️ Lục Sát + Ngũ Quỷ: Nguy cơ gan, lách, tụy. Nếu có thêm bệnh thần kinh thì càng nghiêm trọng!"
        }
    },
    "Tuyệt Mệnh": {
        "base": "Thận, bàng quang, hệ sinh dục",
        "combos": {
            "Lục Sát": "⚠️ Tuyệt Mệnh + Lục Sát: Cảnh báo thêm dạ dày và não bộ.",
            "Họa Hại": "⚠️ Tuyệt Mệnh + Họa Hại: Nguy cơ bệnh liên quan khí quản.",
            "Phục Vị": "⚠️ Tuyệt Mệnh + Phục Vị: Cảnh báo cột sống.",
            "Ngũ Quỷ": "⚠️ Tuyệt Mệnh + Ngũ Quỷ: Bệnh gân cốt và thần kinh (khó chữa hơn)."
        }
    },
    "Ngũ Quỷ": {
        "base": "Thần kinh (càng nhiều Ngũ Quỷ càng phạm vi rộng và nghiêm trọng)",
        "combos": {}
    }
}

# ============================================================
# CẢNH BÁO PHÁP LÝ / HÔN NHÂN (Thẩm Lập Minh)
# ============================================================
LEGAL_AND_MARRIAGE = {
    r"(121|212|696|969|484|848|373|737)": "⚠️ [PHÁP LÝ - Thẩm Lập Minh] Chuỗi Tuyệt Mệnh liền kề: Nguy cơ kiện tụng, tranh chấp pháp lý hoặc thất bại đầu tư đột ngột.",
    r"(131|313|686|868|494|949|272|727)": "⚠️ [TÌNH DUYÊN - Thẩm Lập Minh] Nhiều Thiên Y liên tiếp: Có thể đa mối tình đồng thời hoặc nguy cơ tình tay ba.",
    r"(161|616|474|747|383|838|292|929)": "⚠️ [ĐÀO HOA - Thẩm Lập Minh] Chuỗi Lục Sát vượng: Dễ bị cuốn vào tình cảm phức tạp, mệt mỏi vì người khác giới."
}

# ============================================================
# BÁT CỰC LINH SỐ (Thẩm Lập Minh)
# ============================================================
BAT_CUC_CODES = {
    r"(419|143|678|762|391|934|287|826)": "💼 Thăng Quan vô địch (Sinh Khí + Diên Niên): Quý nhân nâng đỡ nhấc lên ghế lãnh đạo.",
    r"(213|127|694|968|486|849|372|731)": "💎 Đầu tư Siêu Tốc (Tuyệt Mệnh + Thiên Y): Liều ăn nhiều, tạo ra lợi nhuận khủng.",
    r"(219|126|691|962|487|843|378|734)": "🏢 Bất Động Sản/Tự chủ (Tuyệt Mệnh + Diên Niên): Ôm đất kinh doanh, bươn chải mạnh mẽ.",
    r"(413|149|672|768|394|931|286|827)": "❤️ Hôn nhân Vượng phu (Sinh Khí + Thiên Y): Tình duyên cực tốt, quý nhân đem tài lộc đến.",
    r"(613|168|472|749|386|831|294|927)": "💘 Đào hoa Thôi hôn (Lục Sát + Thiên Y): Biến giao tế thành tiền bạc và hôn nhân tốt.",
    r"(314|139|682|867|493|941|276|728)": "💸 Hao tài Anh em (Thiên Y + Sinh Khí): Thích bao bạn bè, kiếm được bao nhiêu xài hết.",
    r"(316|138|683|861|492|947|274|729)": "💄 Hao tài Tình ái (Thiên Y + Lục Sát): Làm ra tiền thì dâng hết cho người khác giới.",
}


# ============================================================
# MÔ-ĐUN SỨC KHỎE MỞ RỘNG (ADH Gen1 + TLM Gen2 + Vũ Phác Gen3)
# ============================================================
HEALTH_ISSUES_TLM = {
    # ─── 3 CUNG TỐT — Cung chữa bệnh; quá nhiều thì chú ý (Vũ Phác) ───
    "Thiên Y":    "✅ Cung chữa bệnh · Quá nhiều: huyết áp cao, tuần hoàn huyết dịch, mắt/mũi/tai (VP).",
    "Sinh Khí":   "✅ Cung chữa bệnh · Quá nhiều: dạ dày, mắt/tai/mũi — bệnh dễ nhận ra, không nguy (VP).",
    "Diên Niên":  "✅ Cung chữa bệnh · Quá nhiều: khớp cổ/vai/gáy, hệ thần kinh, tim, mất ngủ (VP).",
    # ─── 5 CUNG XẤU — Chi tiết đầy đủ 3 lớp (ADH+TLM+VP) ───
    "Phục Vị":    "🏥 Tim mạch, hồi hộp, lo âu thần kinh · Bệnh ủ lâu ngày · Kèm Tuyệt Mệnh → TỬ VONG ĐỘT NGỘT (VP).",
    "Họa Hại":    "🏥 Não bộ, thần kinh, khí quản mãn tính · Kèm Lục Sát → bệnh kéo dài · Kèm Ngũ Quỷ → não khó chữa (TLM).",
    "Lục Sát":    "🏥 Ruột, tiêu hóa, bệnh da liễu, u uất · Kèm Tuyệt Mệnh → da+khí quản · Kèm Ngũ Quỷ → gan/lách/tụy (TLM/VP).",
    "Tuyệt Mệnh": "🏥 Gan, thận, bàng quang, sinh dục, tiểu đường · Kèm Lục Sát → dạ dày/não · Kèm Họa Hại → khí quản (VP).",
    "Ngũ Quỷ":    "🏥 Tim đột phát, tuần hoàn huyết, tai nạn máu chảy, bệnh ẩn · Kèm Tuyệt Mệnh → NGUY CƠ UNG THƯ (VP).",
}
HUNG_TINH = {"Phục Vị", "Họa Hại", "Lục Sát", "Tuyệt Mệnh", "Ngũ Quỷ"}

# ============================================================
# TỔ HỢP CỰC HUNG (Vũ Phác Gen 3)
# ============================================================
EXTREME_COMBOS = [
    (r"(18|81|79|97|36|63|24|42).{0,4}(12|21|69|96|84|48|37|73)|(12|21|69|96|84|48|37|73).{0,4}(18|81|79|97|36|63|24|42)",
     "☠️ [VŨ PHÁC - CỰC NGUY] Ngũ Quỷ + Tuyệt Mệnh: Không chết cũng mất mạng · Nguy cơ UNG THƯ hoặc tai nạn nguy hiểm!"),
    (r"(18|81|79|97|36|63|24|42).?(18|81|79|97|36|63|24|42).?(18|81|79|97|36|63|24|42)",
     "⚠️ [VŨ PHÁC] 3 Ngũ Quỷ liên tiếp: Rối loạn tinh thần nặng, tim/tuần hoàn nguy, tiền mất bất ngờ."),
    (r"(12|21|69|96|84|48|37|73).{0,4}(17|71|89|98|46|64|23|32)|(17|71|89|98|46|64|23|32).{0,4}(12|21|69|96|84|48|37|73)",
     "⚠️ [VŨ PHÁC] Tuyệt Mệnh + Họa Hại: Đầu tư thất bại + kiện tụng · Luật sư hưởng lợi."),
    (r"(12|21|69|96|84|48|37|73).{0,4}(16|61|47|74|38|83|29|92)|(16|61|47|74|38|83|29|92).{0,4}(12|21|69|96|84|48|37|73)",
     "⚠️ [VŨ PHÁC] Tuyệt Mệnh + Lục Sát: Đào hoa khắp thiên hạ, tính khí kém, tình cảm cực đoan."),
    (r"(18|81|79|97|36|63|24|42).{0,4}(16|61|47|74|38|83|29|92)|(16|61|47|74|38|83|29|92).{0,4}(18|81|79|97|36|63|24|42)",
     "⚠️ [VŨ PHÁC] Ngũ Quỷ + Lục Sát: Hôn nhân biến hóa (ngoại tình, ly hôn, tình tay ba)."),
    (r"(18|81|79|97|36|63|24|42).{0,4}(17|71|89|98|46|64|23|32)|(17|71|89|98|46|64|23|32).{0,4}(18|81|79|97|36|63|24|42)",
     "⚠️ [VŨ PHÁC] Ngũ Quỷ + Họa Hại: Âm linh phá tài, tiền vào qua đường tối rồi biến mất bí ẩn."),
]

# ============================================================
# HÔN NHÂN THEO CUNG + CẢNH BÁO NỮ GIỚI (Vũ Phác Gen 3)
# ============================================================
MARRIAGE_BY_CUNG = {
    "Thiên Y":    "💝 Chính đào hoa — dễ gặp đối tượng lý tưởng, tình cảm ngọt ngào. Chú ý: quá nhiều Thiên Y gây biến động hôn nhân.",
    "Sinh Khí":   "💝 Tùy duyên, không cưỡng cầu, quan hệ hòa hiệp, hôn nhân ngọt ngào.",
    "Diên Niên":  "💍 Chuyên nhất, yêu cầu cao, thà ít mà chất lượng. NỮ dùng 19/91/87 → tính lão đại quá mạnh → hại hôn nhân.",
    "Phục Vị":    "🔄 Hay lặp lại quan hệ cũ, khó thoát khỏi tình yêu đầu, bệnh ủ trong bóng tối.",
    "Lục Sát":    "⚠️ Thiên đào hoa loạn — tình cảm phức tạp, dễ bị cầm tù trong cảm xúc. Phụ nữ Lục Sát dễ u uất.",
    "Họa Hại":    "⚠️ Hay tranh cãi trong tình yêu, lời sắc bén tổn thương đối phương.",
    "Ngũ Quỷ":    "⚠️ Hôn nhân đa biến — ly hôn, chia tay, người thứ ba. Thiếu an toàn, phản phục vô thường.",
    "Tuyệt Mệnh": "⚠️ Quản lý tình cảm kém, tính cực đoan. KHÔNG nên có ở 4 vị trí cuối dãy số quan trọng.",
}
FEMALE_DIENNIÊN_STRONG = {"19", "91", "87", "78"}


def map_pair_ADH(d1, d2):
    """
    Tầng 1 (Ái Đức Hoa): Xác định Cung đúng từ cặp số.
    - 0 ở đầu hoặc cuối: Phục Vị (nhân đôi chữ số còn lại)
    - 5 ở đầu: Phục Vị (tương đồng số sau)
    - 5 ở giữa: Cầu nối → tương đồng số TRƯỚC nó
    Trả về: (mapped_pair, origin_tag)
    origin_tag: 'normal' | 'from_0' | 'from_5'
    """
    if d1 == '0' and d2 == '0':
        return None, None
    if d1 == '0':
        return d2 + d2, 'from_0'
    if d2 == '0':
        return d1 + d1, 'from_0'
    if d1 == '5':
        return d2 + d2, 'from_5'
    if d2 == '5':
        return d1 + d1, 'from_5'
    return d1 + d2, 'normal'


def extract_pairs(number):
    """
    Tầng 1 (ADH): Xác định Cung.
    Tầng 2 (TLM): Gán nhãn định tính ẩn/phóng đại khi gốc là 0/5.
    """
    number = re.sub(r'\D', '', number)
    parts = []

    for i in range(len(number) - 1):
        d1 = number[i]
        d2 = number[i + 1]

        mapped, origin = map_pair_ADH(d1, d2)
        if mapped is None:
            continue

        original = d1 + d2

        if mapped in MAPPING:
            info = MAPPING[mapped]
            cung = info[0]

            # Tầng 2 - Thẩm Lập Minh: định tính từ gốc 0/5
            tlm_note = ""
            if origin == 'from_0':
                if cung in HUNG_TINH:
                    tlm_note = " [TLM⚠️ ẨN TÍNH: Hung tinh bị ẩn/ủ trong bóng tối, bệnh ngầm, quỹ đen]"
                else:
                    tlm_note = " [TLM: Vận may/khí lực ẩn, không lộ ra ngoài]"
            elif origin == 'from_5':
                if cung in HUNG_TINH:
                    tlm_note = " [TLM🔥 PHÓNG ĐẠI: Hung tinh bùng phát tường minh, tai họa dễ nhìn thấy!]"
                else:
                    tlm_note = " [TLM✨ PHÓNG ĐẠI: Vận may/cơ hội đột biến dễ thấy, bùng nổ bên ngoài]"

            parts.append({
                "time_idx": f"T{len(parts)+1}",
                "original": original,
                "mapped": mapped,
                "origin": origin,
                "tlm_note": tlm_note,
                "info": info,
            })
    return parts


def analyze_numerology_v31(number):
    clean_str = re.sub(r'\D', '', number)
    if not clean_str:
        return

    pairs = extract_pairs(clean_str)

    print(f"==================================================")
    print(f" [V3.1] TỔNG THỂ NĂNG LƯỢNG SỐ                  ")
    print(f"      Ái Đức Hoa + Thẩm Lập Minh                 ")
    print(f"      DÃY SỐ: {number}                            ")
    print(f"==================================================\n")

    # -----------------------------------------------
    print("--------------------------------------------------")
    print(" [1]. PHÂN TÍCH TỪNG GIAI ĐOẠN THEO DÃY SỐ       ")
    print("      (Logic 0/5 chuẩn theo Ái Đức Hoa)          ")
    print("--------------------------------------------------")
    career_scores = {}
    cung_seq = []  # theo thứ tự
    
    for p in pairs:
        cung, hanh, lvl = p['info']
        cung_seq.append(cung)
        career_scores[cung] = career_scores.get(cung, 0) + (5 - lvl)

        # Tầng 1 chú thích (Ái Đức Hoa)
        adh_note = ""
        if p['origin'] == 'from_0':
            adh_note = f" ← ADH: gốc '{p['original']}' (số 0) → Phục Vị"
        elif p['origin'] == 'from_5':
            adh_note = f" ← ADH: gốc '{p['original']}' (số 5, cầu nối) → Phục Vị"

        print(f"  {p['time_idx']}: [{p['mapped']}]{adh_note}")
        print(f"      → {cung} | Hành {hanh}{p['tlm_note']}")

    # -----------------------------------------------
    print("\n--------------------------------------------------")
    print(" [2]. HÓA GIẢI SÁT KHÍ                           ")
    print("      Thiên Y bắt nạt Tuyệt Mệnh                 ")
    print("      Diên Niên áp Lục Sát                        ")
    print("--------------------------------------------------")
    unmitigated = {"Tuyệt Mệnh": 0, "Lục Sát": 0, "Ngũ Quỷ": 0, "Họa Hại": 0}
    mitigation_log = []

    for i, p in enumerate(pairs):
        cung = p['info'][0]
        if cung in unmitigated:
            unmitigated[cung] += 1
            mitigation_log.append(f"  ⚠️ T{i+1}: Gặp hung tinh '{cung}' ({p['original']})")
        if cung == "Thiên Y" and unmitigated["Tuyệt Mệnh"] > 0:
            unmitigated["Tuyệt Mệnh"] -= 1
            mitigation_log.append(f"  ✅ T{i+1}: Thiên Y ({p['mapped']}) HÓA GIẢI Tuyệt Mệnh trước đó.")
        if cung == "Diên Niên" and unmitigated["Lục Sát"] > 0:
            unmitigated["Lục Sát"] -= 1
            mitigation_log.append(f"  ✅ T{i+1}: Diên Niên ({p['mapped']}) áp Lục Sát trước đó.")

    if mitigation_log:
        for m in mitigation_log:
            print(m)
        print("\n  [TỔNG KẾT TỒN ĐỌNG]:")
        all_safe = True
        for k, v in unmitigated.items():
            if v > 0:
                print(f"  ❌ Còn {v} hung '{k}' chưa được hóa giải — Cần bổ sung số Cát Tinh!")
                all_safe = False
        if all_safe:
            print("  🎉 Tất cả hung tinh đã được trấn yểm!")
    else:
        print("  ✅ Không phát hiện hung tinh trong dãy số.")

    # -----------------------------------------------
    print("\n--------------------------------------------------")
    print(" [3]. PHÂN TÍCH CHUỖI NGUYÊN NHÂN - KẾT QUẢ      ")
    print("      (Trước Cát Tinh → Cát Tinh → Sau Cát Tinh) ")
    print("--------------------------------------------------")
    cat_tinh_set = {"Thiên Y", "Sinh Khí", "Diên Niên"}
    chain_found = False
    for i, p in enumerate(pairs):
        cung = p['info'][0]
        if cung in cat_tinh_set:
            if i > 0 and i < len(pairs) - 1:
                prev = pairs[i-1]['info'][0]
                nxt  = pairs[i+1]['info'][0]
                print(f"  🔗 [{prev}] → {cung} → [{nxt}]")
                print(f"     ➡️ Nguyên nhân có {cung}: Bắt nguồn từ đặc tính [{prev}].")
                print(f"     ⬅️ Vượng khí {cung} tiêu tán vào [{nxt}].")
                chain_found = True
            elif i > 0 and i == len(pairs) - 1:
                prev = pairs[i-1]['info'][0]
                print(f"  🔗 [{prev}] → {cung} (Cuối dãy — Kết thúc có Hậu!)")
                print(f"     ➡️ Khởi nguồn bằng [{prev}], gặt hái ở {cung}.")
                chain_found = True
    if not chain_found:
        print("  Dãy số không đủ dài để xác định chuỗi Cát Tinh.")

    # -----------------------------------------------
    print("\n--------------------------------------------------")
    print(" [4]. CẢNH BÁO SỨC KHỎE                          ")
    print("      ADH (Gen1): 5 cung xấu + TLM (Gen2): cả 8 cung ")
    print("--------------------------------------------------")
    cung_in_number = set(p['info'][0] for p in pairs)
    health_warned = False

    for cung in cung_in_number:
        if cung in HEALTH_ISSUES_TLM:
            label = "🏥" if cung in HUNG_TINH else "💊"
            print(f"  {label} {cung}: {HEALTH_ISSUES_TLM[cung]}")
            health_warned = True

    # Cảnh báo đặc biệt nếu 0 gây Phục Vị ẩn hung tinh
    for p in pairs:
        if p['origin'] == 'from_0' and p['info'][0] in HUNG_TINH:
            print(f"  ⚠️ [TLM - CẢNH BÁO ẨN BỆNH] Gốc số 0 tại '{p['original']}': {p['info'][0]} đang bị ẩn → Bệnh ngầm khó phát hiện!")
    for p in pairs:
        if p['origin'] == 'from_5' and p['info'][0] in HUNG_TINH:
            print(f"  🔥 [TLM - CẤP TÍNH] Gốc số 5 tại '{p['original']}': {p['info'][0]} đột phát → Bệnh bùng phát cấp tính!")

    if not health_warned:
        print("  ✅ Dãy số chủ yếu là Cát Tinh, không có cảnh báo sức khoẻ nghiêm trọng.")

    print("\n  [Logic tích hợp] ADH Gen1: Thiên Y/Sinh Khí/Diên Niên = cung HÓA GIẢI, không có bệnh tiên thiên.")
    print("  TLM Gen2 mở rộng: Cả 8 cung đều có điểm chú ý, nhưng 3 cung tốt ở mức nhẹ hơn rất nhiều.")

    # -----------------------------------------------
    print("\n--------------------------------------------------")
    print(" [5]. CẢNH BÁO PHÁP LÝ & HÔN NHÂN           ")
    print("      (Thẩm Lập Minh)                            ")
    print("--------------------------------------------------")
    legal_found = False
    for pat, msg in LEGAL_AND_MARRIAGE.items():
        if re.search(pat, clean_str):
            print(f"  {msg}")
            legal_found = True
    if not legal_found:
        print("  ✅ Không phát hiện chuỗi số nguy hiểm về pháp lý hay tình ái.")

    # -----------------------------------------------
    print("\n--------------------------------------------------")
    print(" [6]. MẬT MÃ BÁT CỰC LINH SỐ (Thẩm Lập Minh)   ")
    print("--------------------------------------------------")
    bat_cuc_found = False
    for pat, mean in BAT_CUC_CODES.items():
        if re.search(pat, clean_str):
            print(f"  🎯 {mean}")
            bat_cuc_found = True
    if not bat_cuc_found:
        print("  Dãy chưa tụ đủ cục diện Mật mã VIP.")

    # -----------------------------------------------
    print("\n--------------------------------------------------")
    print(" [7]. ĐỊNH HƯỚNG SỰ NGHIỆP (ADH Q2 — Theo cặp số)")
    print("--------------------------------------------------")
    cung_score = {}
    for p in pairs:
        cung = p['info'][0]
        cung_score[cung] = cung_score.get(cung, 0) + 1

    printed_pairs = set()
    for p in pairs:
        key = p['mapped']
        if key in CAREER_DETAILS and key not in printed_pairs:
            title, desc = CAREER_DETAILS[key]
            print(f"  🔢 {key} → {title}")
            print(f"     {desc}")
            printed_pairs.add(key)

    best_cung = max(cung_score, key=cung_score.get) if cung_score else "Chưa rõ"
    print(f"\n  ⚜️ Cung chủ đạo: {best_cung} (xuất hiện {cung_score.get(best_cung,0)} lần)")

    # -----------------------------------------------
    print("\n--------------------------------------------------")
    print(" [8]. HÓA GIẢI HẬU THIÊN (Ái Đức Hoa Q2)        ")
    print("      Gợi ý điều chỉnh số điện thoại/biển số    ")
    print("--------------------------------------------------")
    hung_in_number = set(p['info'][0] for p in pairs) & HUNG_TINH
    if hung_in_number:
        for h in hung_in_number:
            if h in MITIGATION_GUIDE:
                print(f"  🔧 {h}: {MITIGATION_GUIDE[h]}")
    else:
        print("  ✅ Dãy số không có hung tinh cần hoá giải hậu thiên.")

    # -----------------------------------------------
    print("\n--------------------------------------------------")
    print(" [9]. TỔ HỢP CỰC HUNG (Vũ Phác Gen 3)           ")
    print("      Chuỗi số nguy hiểm nhất cần đặc biệt chú ý")
    print("--------------------------------------------------")
    extreme_found = False
    for pattern, msg in EXTREME_COMBOS:
        if re.search(pattern, clean_str):
            print(f"  {msg}")
            extreme_found = True
    if not extreme_found:
        print("  ✅ Không phát hiện tổ hợp cực hung theo Vũ Phác.")

    # -----------------------------------------------
    print("\n--------------------------------------------------")
    print(" [10]. HÔN NHÂN & TÌNH CẢM (Vũ Phác Gen 3)      ")
    print("--------------------------------------------------")
    # Hiển thị đặc tính tình cảm theo cung chủ đạo
    if best_cung in MARRIAGE_BY_CUNG:
        print(f"  {MARRIAGE_BY_CUNG[best_cung]}")
    # Cảnh báo nữ giới nếu số kết thúc bằng các cặp mạnh của Diên Niên
    last_two = clean_str[-2:] if len(clean_str) >= 2 else ""
    if last_two in FEMALE_DIENNIÊN_STRONG:
        print(f"  ⚠️ [NỮ GIỚI - Vũ Phác] Số kết thúc {last_two} (Diên Niên cường): Năng lượng lãnh đạo quá lớn → KHÔNG tốt cho hôn nhân nữ giới!")
    # Quy tắc Vũ Phác: Tuyệt Mệnh không nên ở 4 vị trí cuối
    last_four_pairs = [p['mapped'] for p in pairs[-4:]] if len(pairs) >= 4 else []
    tm_pairs = {"12","21","69","96","84","48","37","73"}
    if any(p in tm_pairs for p in last_four_pairs):
        print(f"  ⚠️ [VŨ PHÁC] Tuyệt Mệnh xuất hiện trong 4 vị trí cuối dãy số — ảnh hưởng đến tài lộc và tình cảm!")

    print(f"\n==================================================")
    print(f" HOÀN TẤT TRÍCH XUẤT V3.3 — ADH Q1+Q2 + TLM + VP")
    print(f"==================================================\n")


if __name__ == "__main__":
    import sys
    test_num = sys.argv[1] if len(sys.argv) > 1 else "0909154153"
    analyze_numerology_v31(test_num)
