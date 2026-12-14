"""Phần 1 (AI-0): bộ kiểm thử đơn vị tự viết cho ctdl.py và lich_sac.py (FR-01 đến FR-03)."""
from ctdl import LinkedQueue, LinkedStack
from lich_sac import LichSac


def _kiem_tra_ngoai_le(loai_loi, thong_bao, ham):
    """Kiểm tra hàm phải ném đúng loại ngoại lệ và đúng thông báo."""
    try:
        ham()
    except loai_loi as err:
        assert str(err) == thong_bao, f'báo "{err}", cần "{thong_bao}"'
        return
    raise AssertionError(f'phải báo {loai_loi.__name__}("{thong_bao}")')


def test_queue_rong_mot_phan_tu_va_them_lai():
    q = LinkedQueue()
    assert q.is_empty() and q.size() == 0 and q.to_list() == []
    _kiem_tra_ngoai_le(IndexError, "hàng đợi rỗng", q.dequeue)
    _kiem_tra_ngoai_le(IndexError, "hàng đợi rỗng", q.peek)

    q.enqueue("A")
    assert not q.is_empty() and q.size() == 1
    assert q.head is q.tail and q.peek() == "A"
    assert q.dequeue() == "A"
    assert q.is_empty() and q.size() == 0 and q.head is None and q.tail is None

    # Hàng vừa rỗng rồi thêm lại nhiều phần tử
    q.enqueue("B")
    q.enqueue("C")
    assert q.to_list() == ["B", "C"] and q.tail.value == "C" and q.size() == 2
    assert q.dequeue() == "B" and q.dequeue() == "C"
    assert q.head is None and q.tail is None


def test_queue_roi_hang_cac_vi_tri():
    q = LinkedQueue()
    assert q.roi_hang("X") is False

    q.enqueue("A")
    assert q.roi_hang("X") is False and q.size() == 1
    assert q.roi_hang("A") is True
    assert q.is_empty() and q.size() == 0 and q.head is None and q.tail is None

    for x in ["A", "B", "C", "B", "D"]:
        q.enqueue(x)
    # Rời đầu hàng
    assert q.roi_hang("A") is True
    assert q.to_list() == ["B", "C", "B", "D"] and q.size() == 4 and q.head.value == "B"
    # Rời cuối hàng: phải lùi tail
    assert q.roi_hang("D") is True
    assert q.to_list() == ["B", "C", "B"] and q.size() == 3 and q.tail.value == "B"
    q.enqueue("E")
    assert q.to_list() == ["B", "C", "B", "E"] and q.tail.value == "E"
    # Rời phần tử trùng: chỉ bỏ node đầu tiên khớp
    assert q.roi_hang("B") is True
    assert q.to_list() == ["C", "B", "E"] and q.size() == 3


def test_stack_bien_peek_va_clear():
    s = LinkedStack()
    assert s.is_empty() and s.size() == 0
    _kiem_tra_ngoai_le(IndexError, "ngăn xếp rỗng", s.pop)
    _kiem_tra_ngoai_le(IndexError, "ngăn xếp rỗng", s.peek)

    s.push("X")
    assert s.peek() == "X" and s.peek() == "X" and s.size() == 1
    assert s.pop() == "X" and s.is_empty() and s.size() == 0

    for x in [10, 20, 30]:
        s.push(x)
    assert s.size() == 3 and s.peek() == 30
    s.clear()
    assert s.is_empty() and s.size() == 0 and s.head is None
    _kiem_tra_ngoai_le(IndexError, "ngăn xếp rỗng", s.pop)

    s.push(99)
    assert s.size() == 1 and s.pop() == 99 and s.is_empty()


def test_lich_dat_trung_va_huy_cac_vi_tri():
    lich = LichSac()
    assert lich.huy_lich("51K-111.11") is False
    lich.dat_lich("51K-111.11")
    lich.dat_lich("51K-222.22")
    lich.dat_lich("51K-333.33")
    _kiem_tra_ngoai_le(ValueError, "Xe đã có lịch sạc", lambda: lich.dat_lich("51K-222.22"))
    assert lich.ds_lich == ["51K-111.11", "51K-222.22", "51K-333.33"]

    assert lich.huy_lich("51K-999.99") is False
    assert lich.huy_lich("51K-333.33") is True
    assert lich.ds_lich == ["51K-111.11", "51K-222.22"]
    assert lich.huy_lich("51K-111.11") is True
    assert lich.ds_lich == ["51K-222.22"]


def test_lich_hoan_tac_va_lam_lai_vi_tri_bat_ky():
    lich = LichSac()
    assert lich.hoan_tac() is None
    assert lich.lam_lai() is None

    for bs in ["51K-111.11", "51K-222.22", "51K-333.33"]:
        lich.dat_lich(bs)
    assert lich.huy_lich("51K-222.22") is True
    assert lich.huy_lich("51K-333.33") is True
    assert lich.ds_lich == ["51K-111.11"]

    # Hoàn tác hai lần huỷ: phải khôi phục đúng vị trí ban đầu
    assert lich.hoan_tac() == "51K-333.33"
    assert lich.ds_lich == ["51K-111.11", "51K-333.33"]
    assert lich.hoan_tac() == "51K-222.22"
    assert lich.ds_lich == ["51K-111.11", "51K-222.22", "51K-333.33"]

    # Làm lại lại huỷ giữa
    assert lich.lam_lai() == "51K-222.22"
    assert lich.ds_lich == ["51K-111.11", "51K-333.33"]

    # Hoàn tác hết toàn bộ lịch sử
    assert lich.hoan_tac() == "51K-222.22"
    assert lich.hoan_tac() == "51K-333.33"
    assert lich.hoan_tac() == "51K-222.22"
    assert lich.hoan_tac() == "51K-111.11"
    assert lich.ds_lich == []
    assert lich.hoan_tac() is None


def test_lich_thao_tac_moi_xoa_lam_lai():
    lich = LichSac()
    lich.dat_lich("51K-111.11")
    lich.dat_lich("51K-222.22")
    assert lich.hoan_tac() == "51K-222.22"

    # Thao tác lỗi không làm mất khả năng làm lại
    _kiem_tra_ngoai_le(ValueError, "Xe đã có lịch sạc", lambda: lich.dat_lich("51K-111.11"))
    assert lich.huy_lich("51K-999.99") is False

    # Thao tác mới thành công phải xóa sạch _lam_lai
    lich.dat_lich("51K-333.33")
    assert lich.lam_lai() is None
    assert lich.ds_lich == ["51K-111.11", "51K-333.33"]

    assert lich.hoan_tac() == "51K-333.33"
    assert lich.huy_lich("51K-111.11") is True
    assert lich.lam_lai() is None
    assert lich.ds_lich == []
