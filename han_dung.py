"""Quản lý lô thuốc theo hạn dùng ở nhà thuốc Pharmacity: hết hạn trước, xuất trước."""


def make_lots():
    """Có sẵn. Dữ liệu mẫu: list các lô [mã lô, tên thuốc, hạn dùng YYYY-MM-DD] theo thứ tự nhập kho."""
    return [["L01", "Paracetamol 500mg", "2027-03-15"], ["L02", "Vitamin C", "2026-11-30"],
            ["L03", "Oresol", "2027-01-10"], ["L04", "Siro ho", "2026-08-05"]]


def check_date(text):
    """Ngày dạng YYYY-MM-DD, năm 2020-2040, tháng 01-12, ngày 01-31; trả chuỗi đã bỏ khoảng trắng; sai thì ValueError."""
    s = text.strip()
    if len(s) != 10 or s[4] != "-" or s[7] != "-":
        raise ValueError("Ngày phải có dạng YYYY-MM-DD hợp lệ")
    y_str, m_str, d_str = s[:4], s[5:7], s[8:]
    if not (y_str.isdigit() and m_str.isdigit() and d_str.isdigit()):
        raise ValueError("Ngày phải có dạng YYYY-MM-DD hợp lệ")
    try:
        year = int(y_str)
        month = int(m_str)
        day = int(d_str)
    except ValueError:
        raise ValueError("Ngày phải có dạng YYYY-MM-DD hợp lệ")
    if not (2020 <= year <= 2040 and 1 <= month <= 12 and 1 <= day <= 31):
        raise ValueError("Ngày phải có dạng YYYY-MM-DD hợp lệ")
    return s


def add_lot(lots, code, drug, date_text):
    """Nhập lô mới vào cuối; mã lô viết hoa, không trùng; trả mã lô."""
    clean_code = code.replace(" ", "").strip().upper()
    if not clean_code:
        raise ValueError("Mã lô không được để trống")
    for lot in lots:
        if lot[0].upper() == clean_code:
            raise ValueError(f"Mã lô đã có: {clean_code}")
    clean_drug = drug.strip()
    if not clean_drug:
        raise ValueError("Tên thuốc không được để trống")
    clean_date = check_date(date_text)
    lots.append([clean_code, clean_drug, clean_date])
    return clean_code


def sort_by_expiry(lots):
    """List MỚI các lô xếp hạn dùng tăng dần, cùng hạn thì theo mã lô; Insertion sort, không sửa lots."""
    result = [[lot[0], lot[1], lot[2]] for lot in lots]
    for i in range(1, len(result)):
        cur = result[i]
        cur_date = cur[2]
        cur_code = cur[0]
        j = i - 1
        while j >= 0 and (result[j][2] > cur_date or (result[j][2] == cur_date and result[j][0] > cur_code)):
            result[j + 1] = result[j]
            j -= 1
        result[j + 1] = cur
    return result


def next_to_sell(lots):
    """Lấy ra lô có hạn dùng sớm nhất (cùng hạn: mã nhỏ hơn) để bán trước; trả lô đó."""
    if not lots:
        raise ValueError("Kho trống")
    best_idx = 0
    for i in range(1, len(lots)):
        if lots[i][2] < lots[best_idx][2] or (
            lots[i][2] == lots[best_idx][2] and lots[i][0] < lots[best_idx][0]
        ):
            best_idx = i
    return lots.pop(best_idx)


def expired(lots, today_text):
    """Các lô có hạn dùng TRƯỚC ngày today, xếp theo hạn dùng."""
    today = check_date(today_text)
    filtered = [lot for lot in lots if lot[2] < today]
    return sort_by_expiry(filtered)
