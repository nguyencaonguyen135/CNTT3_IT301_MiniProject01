"""Quản lý hàng chờ và điều phối xe vào trụ sạc."""
import re
from collections import deque

from ctdl import LinkedQueue


def chuan_hoa_bien_so(bien_so_text):
    """Chuẩn hóa biển số dạng 2 số, 1 chữ, 3 số, dấu chấm, 2 số."""
    if not isinstance(bien_so_text, str):
        raise ValueError("Biển số không hợp lệ")
    bien_so = bien_so_text.strip().upper()
    if re.fullmatch(r"[0-9]{2}[A-Z]-[0-9]{3}\.[0-9]{2}", bien_so) is None:
        raise ValueError("Biển số không hợp lệ")
    return bien_so


class TramSac:
    def __init__(self):
        self.hang_uu_tien = LinkedQueue()
        self.hang_thuong = LinkedQueue()
        self.gan_day = deque(maxlen=5)
        self._uu_tien_lien_tiep = 0

    def xe_den(self, bien_so_text, pin_text):
        bien_so = chuan_hoa_bien_so(bien_so_text)
        if (not isinstance(pin_text, str)
                or re.fullmatch(r"[+-]?[0-9]+", pin_text.strip()) is None):
            raise ValueError("Pin phải là số nguyên từ 0 đến 100")
        pin = int(pin_text.strip())
        if not 0 <= pin <= 100:
            raise ValueError("Pin phải là số nguyên từ 0 đến 100")
        if (bien_so in self.hang_uu_tien.to_list()
                or bien_so in self.hang_thuong.to_list()):
            raise ValueError("Xe đã có trong hàng chờ")

        if pin < 20:
            self.hang_uu_tien.enqueue(bien_so)
            return ("uu_tien", bien_so)
        self.hang_thuong.enqueue(bien_so)
        return ("thuong", bien_so)

    def goi_xe(self):
        if (self._uu_tien_lien_tiep >= 3
                and not self.hang_thuong.is_empty()):
            bien_so = self.hang_thuong.dequeue()
            self._uu_tien_lien_tiep = 0
        elif not self.hang_uu_tien.is_empty():
            bien_so = self.hang_uu_tien.dequeue()
            self._uu_tien_lien_tiep += 1
        elif not self.hang_thuong.is_empty():
            bien_so = self.hang_thuong.dequeue()
            self._uu_tien_lien_tiep = 0
        else:
            return None

        self.gan_day.append(bien_so)
        return bien_so

    def so_xe_cho(self):
        return self.hang_uu_tien.size(), self.hang_thuong.size()

    def roi_hang(self, bien_so_text):
        bien_so = chuan_hoa_bien_so(bien_so_text)
        if self.hang_uu_tien.roi_hang(bien_so):
            return True
        return self.hang_thuong.roi_hang(bien_so)
