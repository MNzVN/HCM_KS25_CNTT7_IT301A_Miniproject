"""Kiểm thử bổ sung các trường hợp biên cho cấu trúc dữ liệu và lịch sạc."""
import pytest
from ctdl import LinkedQueue, LinkedStack
from lich_sac import LichSac


def test_queue_rong_va_peek():
    q = LinkedQueue()
    assert q.is_empty() and q.size() == 0
    with pytest.raises(IndexError, match="hàng đợi rỗng"):
        q.dequeue()
    with pytest.raises(IndexError, match="hàng đợi rỗng"):
        q.peek()


def test_queue_xoa_dau_cuoi_va_giu_head_tail():
    q = LinkedQueue()
    for x in (1, 2, 3):
        q.enqueue(x)
    assert q.roi_hang(1) is True
    assert q.roi_hang(3) is True
    assert q.to_list() == [2]
    assert q.head is q.tail
    assert q.dequeue() == 2
    assert q.head is None and q.tail is None and q.size() == 0


def test_queue_roi_hang_khong_tim_thay_va_gia_tri_trung():
    q = LinkedQueue()
    q.enqueue("A")
    q.enqueue("B")
    q.enqueue("A")
    assert q.roi_hang("X") is False
    assert q.roi_hang("A") is True
    assert q.to_list() == ["B", "A"]


def test_stack_rong_clear_va_thu_tu():
    s = LinkedStack()
    with pytest.raises(IndexError, match="ngăn xếp rỗng"):
        s.pop()
    with pytest.raises(IndexError, match="ngăn xếp rỗng"):
        s.peek()
    for x in (1, 2, 3):
        s.push(x)
    assert s.peek() == 3 and s.size() == 3
    s.clear()
    assert s.is_empty() and s.size() == 0


def test_lich_tu_choi_trung_va_huy_khong_ton_tai():
    lich = LichSac()
    lich.dat_lich("A")
    with pytest.raises(ValueError, match="Xe đã có lịch sạc"):
        lich.dat_lich("A")
    assert lich.huy_lich("B") is False
    assert lich.ds_lich == ["A"]


def test_lich_hoan_tac_huy_khoi_phuc_dung_vi_tri():
    lich = LichSac()
    for bs in ("A", "B", "C"):
        lich.dat_lich(bs)
    assert lich.huy_lich("B") is True
    assert lich.ds_lich == ["A", "C"]
    assert lich.hoan_tac() == "B"
    assert lich.ds_lich == ["A", "B", "C"]
    assert lich.lam_lai() == "B"
    assert lich.ds_lich == ["A", "C"]


def test_lich_hoan_tac_dat_va_lam_lai_dat():
    lich = LichSac()
    lich.dat_lich("A")
    assert lich.hoan_tac() == "A" and lich.ds_lich == []
    assert lich.lam_lai() == "A" and lich.ds_lich == ["A"]


def test_thao_tac_moi_xoa_lich_su_lam_lai():
    lich = LichSac()
    lich.dat_lich("A")
    lich.hoan_tac()
    lich.dat_lich("B")
    assert lich.lam_lai() is None
    assert lich.ds_lich == ["B"]


def test_hoan_tac_lien_tiep_nhieu_thao_tac():
    lich = LichSac()
    lich.dat_lich("A")
    lich.dat_lich("B")
    assert lich.hoan_tac() == "B"
    assert lich.hoan_tac() == "A"
    assert lich.ds_lich == []
    assert lich.lam_lai() == "A"
    assert lich.lam_lai() == "B"
    assert lich.ds_lich == ["A", "B"]
