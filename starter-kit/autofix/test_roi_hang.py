"""Mục 4.7 (Pha 2): kiểm thử phương thức roi_hang của LinkedQueue.
Chạy trong thư mục autofix: python -m pytest -q test_roi_hang.py
Khi viết thân hàm test, xoá dòng assert False đi kèm.
"""
from hang_doi import LinkedQueue


def test_roi_o_to_cuoi_hang():
    q = LinkedQueue()
    q.enqueue("PS01")
    q.enqueue("PS02")
    q.enqueue("PS03")

    ket_qua = q.roi_hang("PS03")
    assert ket_qua is True

    q.enqueue("PS04")
    assert q.to_list() == ["PS01", "PS02", "PS04"]


def test_roi_o_to_dau_hang():
    q = LinkedQueue()
    q.enqueue("PS01")
    q.enqueue("PS02")

    ket_qua = q.roi_hang("PS01")
    assert ket_qua is True
    assert q.dequeue() == "PS02"