"""Kiểm thử cấu trúc dữ liệu và lịch sạc, tập trung vào các trường hợp biên."""
from ctdl import LinkedQueue, LinkedStack
from lich_sac import LichSac


def test_queue_rong_va_loi_dequeue():
    hang = LinkedQueue()
    try:
        hang.dequeue()
        assert False
    except IndexError as loi:
        assert str(loi) == "hàng đợi rỗng"
    assert hang.size() == 0


def test_queue_lay_het_roi_them_lai():
    hang = LinkedQueue()
    hang.enqueue("A")
    assert hang.dequeue() == "A"
    assert hang.head is None and hang.tail is None
    hang.enqueue("B")
    assert hang.dequeue() == "B"
    assert hang.size() == 0


def test_queue_roi_hang_o_dau_cuoi_va_duy_nhat():
    hang = LinkedQueue()
    for gia_tri in ("A", "B", "C"):
        hang.enqueue(gia_tri)
    assert hang.roi_hang("A") is True
    assert hang.roi_hang("C") is True
    assert hang.to_list() == ["B"]
    assert hang.roi_hang("B") is True
    assert hang.head is None and hang.tail is None
    assert hang.size() == 0


def test_queue_roi_node_giua_va_giu_duoc_tail():
    hang = LinkedQueue()
    for gia_tri in ("A", "B", "C"):
        hang.enqueue(gia_tri)
    assert hang.roi_hang("B") is True
    assert hang.to_list() == ["A", "C"]
    assert hang.tail.value == "C"
    assert hang.roi_hang("khong co") is False


def test_stack_rong_clear_va_them_lai():
    ngan = LinkedStack()
    for ten_phuong_thuc in (ngan.pop, ngan.peek):
        try:
            ten_phuong_thuc()
            assert False
        except IndexError as loi:
            assert str(loi) == "ngăn xếp rỗng"
    ngan.push(1)
    ngan.push(2)
    ngan.clear()
    assert ngan.size() == 0 and ngan.is_empty()
    ngan.push(3)
    assert ngan.peek() == 3
    assert ngan.pop() == 3


def test_lich_hoan_tac_lam_lai_va_vi_tri_huy():
    lich = LichSac()
    for bien_so in ("A", "B", "C"):
        lich.dat_lich(bien_so)
    assert lich.huy_lich("B") is True
    assert lich.ds_lich == ["A", "C"]
    assert lich.hoan_tac() == "B"
    assert lich.ds_lich == ["A", "B", "C"]
    assert lich.lam_lai() == "B"
    assert lich.ds_lich == ["A", "C"]


def test_lich_thao_tac_moi_xoa_lam_lai_dang_cho():
    lich = LichSac()
    lich.dat_lich("A")
    assert lich.hoan_tac() == "A"
    lich.dat_lich("B")
    assert lich.lam_lai() is None
    assert lich.ds_lich == ["B"]


def test_lich_trung_va_huy_khong_thay_doi_lich_su():
    lich = LichSac()
    lich.dat_lich("A")
    try:
        lich.dat_lich("A")
        assert False
    except ValueError as loi:
        assert str(loi) == "Xe đã có lịch sạc"
    assert lich.huy_lich("khong co") is False
    assert lich.hoan_tac() == "A"
    assert lich.hoan_tac() is None
