"""Mục 4.7 (Pha 2): kiểm thử phương thức roi_hang của LinkedQueue.
Chạy trong thư mục petjoy: python -m pytest -q test_roi_hang.py
"""
from hang_doi import LinkedQueue


def test_roi_thu_cung_cuoi_hang():
    q = LinkedQueue()

    # Thêm 3 thú cưng vào hàng
    q.enqueue("PJ-111")
    q.enqueue("PJ-222")
    q.enqueue("PJ-333")

    # Cho thú cưng cuối rời hàng
    ket_qua = q.roi_hang("PJ-333")

    # Thêm 1 thú cưng mới
    q.enqueue("PJ-444")

    # Kiểm tra kết quả và thứ tự trong hàng
    assert ket_qua is True
    assert q.to_list() == ["PJ-111", "PJ-222", "PJ-444"]
    assert q.size() == 3
    assert q.tail.value == "PJ-444"


def test_roi_thu_cung_dau_hang():
    q = LinkedQueue()

    # Thêm 2 thú cưng vào hàng
    q.enqueue("PJ-111")
    q.enqueue("PJ-222")

    # Cho thú cưng đầu rời hàng
    ket_qua = q.roi_hang("PJ-111")

    # Kiểm tra kết quả trả về
    assert ket_qua is True
    assert q.to_list() == ["PJ-222"]
    assert q.size() == 1

    # Kiểm tra thú cưng được dequeue tiếp theo
    assert q.dequeue() == "PJ-222"
    assert q.is_empty()
    assert q.tail is None
    assert q.size() == 0