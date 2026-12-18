"""Tính tiền sạc điện theo biểu giá bậc thang."""

BANG_GIA = [(10, 3500), (20, 4000), (None, 4500)]


def tien_sac(kwh, bang_gia=BANG_GIA):
    """Tính tiền theo từng bậc bằng đệ quy."""
    if type(kwh) is not int or not 1 <= kwh <= 200:
        raise ValueError("Số kWh phải là số nguyên từ 1 đến 200")
    if not bang_gia:
        raise ValueError("Bảng giá không hợp lệ")
    gioi_han, don_gia = bang_gia[0]
    if gioi_han is None:
        return kwh * don_gia
    if type(gioi_han) is not int or gioi_han <= 0:
        raise ValueError("Bảng giá không hợp lệ")
    if kwh <= gioi_han:
        return kwh * don_gia
    if len(bang_gia) == 1:
        raise ValueError("Bảng giá không hợp lệ")
    return gioi_han * don_gia + tien_sac(
        kwh - gioi_han, bang_gia[1:]
    )


def dinh_dang_tien(so_tien):
    return f"{so_tien:,}".replace(",", ".")
