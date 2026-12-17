"""Mục 4.7 (Pha 2): kiểm thử phương thức roi_hang của LinkedQueue.
Chạy trong thư mục phonedoc: python -m pytest -q test_roi_hang.py
Khi viết thân hàm test, xoá dòng assert False đi kèm.
"""

from hang_doi import LinkedQueue


def test_roi_may_cuoi_hang():
    q = LinkedQueue()

    q.enqueue("VP001")
    q.enqueue("VP002")
    q.enqueue("VP003")

    ket_qua = q.roi_hang("VP003")

    assert ket_qua == True

    q.enqueue("VP004")

    assert q.to_list() == ["VP001", "VP002", "VP004"]
    assert q.size() == 3
    assert q.tail.value == "VP004"


def test_roi_may_dau_hang():
    q = LinkedQueue()

    q.enqueue("VP001")
    q.enqueue("VP002")

    ket_qua = q.roi_hang("VP001")

    assert ket_qua == True
    assert q.peek() == "VP002"
    assert q.dequeue() == "VP002"
    assert q.is_empty()
    assert q.head is None
    assert q.tail is None
    assert q.size() == 0
