"""Phần 2 (AI-1): chương trình menu VoltGo. Chạy: python main.py"""
from tram_sac import TramSac, chuan_hoa_bien_so
from lich_sac import LichSac
from tien_sac import tien_sac, dinh_dang_tien
from do_hieu_nang import do_goi_het

MENU = """===== VOLTGO - QUẢN LÝ TRẠM SẠC =====
1. Xe đến trạm
2. Gọi xe vào trụ sạc
3. Xe rời hàng chờ
4. Xem hàng chờ
5. Đặt lịch sạc
6. Huỷ lịch sạc
7. Hoàn tác lịch
8. Làm lại lịch
9. Tính tiền sạc
10. Đo hiệu năng hàng đợi
0. Thoát"""


def noi(ds):
    """Nối list biển số thành chuỗi, rỗng thì "trống"."""
    return ", ".join(ds) if ds else "trống"


def main():
    """Vòng lặp menu: in MENU một lần, sau đó mỗi lượt hỏi "Chọn chức năng (0-10): ",
    làm chức năng tương ứng, in một dòng trống. Thông báo đúng từng chữ như mục 3.2 của tài liệu SRS.
    Không dừng vì lỗi ở bất kỳ thao tác nào."""
    # HOAN_THIEN
    tram = TramSac()
    lich = LichSac()
    print(MENU)

    while True:
        lua_chon = input("Chọn chức năng (0-10): ").strip()
        if lua_chon == "0":
            print("Tạm biệt!")
            print()
            return

        if lua_chon not in ("1", "2", "3", "4", "5", "6", "7", "8", "9", "10"):
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 0 đến 10.")
            print()
            continue

        chuc_nang = int(lua_chon)
        if chuc_nang == 1:
            bien_so = input("Biển số: ")
            pin = input("Phần trăm pin: ")
            try:
                loai_hang, bien_so = tram.xe_den(bien_so, pin)
                ten_hang = "ưu tiên" if loai_hang == "uu_tien" else "thường"
                print(f"Đã xếp {bien_so} vào hàng {ten_hang}.")
            except ValueError as loi:
                print(f"Lỗi: {loi}")
        elif chuc_nang == 2:
            bien_so = tram.goi_xe()
            if bien_so is None:
                print("Không có xe đang chờ.")
            else:
                print(f"Mời xe {bien_so} vào trụ sạc.")
        elif chuc_nang == 3:
            try:
                bien_so = chuan_hoa_bien_so(input("Biển số: "))
                if tram.roi_hang(bien_so):
                    print(f"Xe {bien_so} đã rời hàng chờ.")
                else:
                    print("Lỗi: Không tìm thấy xe trong hàng chờ")
            except ValueError as loi:
                print(f"Lỗi: {loi}")
        elif chuc_nang == 4:
            uu_tien, thuong = tram.so_xe_cho()
            print(f"Ưu tiên ({uu_tien}): {noi(tram.hang_uu_tien.to_list())}")
            print(f"Thường ({thuong}): {noi(tram.hang_thuong.to_list())}")
            print(f"Vừa gọi: {noi(list(tram.gan_day))}")
        elif chuc_nang == 5:
            hien_lich = True
            try:
                bien_so = chuan_hoa_bien_so(input("Biển số: "))
                lich.dat_lich(bien_so)
                print(f"Đã đặt lịch cho {bien_so}.")
            except ValueError as loi:
                print(f"Lỗi: {loi}")
                if str(loi) in ("Biển số không hợp lệ", "Xe đã có lịch sạc"):
                    hien_lich = False
            if hien_lich:
                print(f"Lịch sạc: {noi(lich.ds_lich)}")
        elif chuc_nang == 6:
            hien_lich = True
            try:
                bien_so = chuan_hoa_bien_so(input("Biển số: "))
                if lich.huy_lich(bien_so):
                    print(f"Đã huỷ lịch của {bien_so}.")
                else:
                    print("Lỗi: Không có lịch của xe này")
            except ValueError as loi:
                print(f"Lỗi: {loi}")
                if str(loi) == "Biển số không hợp lệ":
                    hien_lich = False
            if hien_lich:
                print(f"Lịch sạc: {noi(lich.ds_lich)}")
        elif chuc_nang == 7:
            bien_so = lich.hoan_tac()
            if bien_so is None:
                print("Không có thao tác để hoàn tác.")
            else:
                print(f"Đã hoàn tác thao tác của {bien_so}.")
            print(f"Lịch sạc: {noi(lich.ds_lich)}")
        elif chuc_nang == 8:
            bien_so = lich.lam_lai()
            if bien_so is None:
                print("Không có thao tác để làm lại.")
            else:
                print(f"Đã làm lại thao tác của {bien_so}.")
            print(f"Lịch sạc: {noi(lich.ds_lich)}")
        elif chuc_nang == 9:
            try:
                try:
                    kwh = int(input("Số kWh: "))
                except ValueError:
                    raise ValueError("Số kWh phải là số nguyên từ 1 đến 200")
                tien = tien_sac(kwh)
                print(f"Tiền sạc {kwh} kWh: {dinh_dang_tien(tien)}đ")
            except ValueError as loi:
                print(f"Lỗi: {loi}")
        elif chuc_nang == 10:
            print("n | list.pop(0) (ms) | LinkedQueue (ms) | deque (ms)")
            for n, ms_list, ms_linked, ms_deque in do_goi_het(
                    [20000, 40000, 80000]):
                print(f"{n} | {ms_list} | {ms_linked} | {ms_deque}")

        print()


if __name__ == "__main__":
    main()
