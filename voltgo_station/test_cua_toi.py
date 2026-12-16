"""Phần 1 (AI-0): bộ test tự viết cho FR-01, FR-02, FR-03.
Ràng buộc C-06: dùng assert và try/except để kiểm tra ngoại lệ (không dùng pytest.raises).
"""
from ctdl import LinkedQueue, LinkedStack
from lich_sac import LichSac


def test_queue_rong_va_ngoai_le():
    """Hàng đợi rỗng: kiểm tra is_empty, size, roi_hang và ngoại lệ dequeue/peek."""
    q = LinkedQueue()
    assert q.is_empty() is True
    assert q.size() == 0
    assert q.to_list() == []
    assert q.roi_hang("51K-111.11") is False

    da_bao_loi = False
    try:
        q.dequeue()
    except IndexError as err:
        assert str(err) == "hàng đợi rỗng"
        da_bao_loi = True
    assert da_bao_loi is True

    da_bao_loi = False
    try:
        q.peek()
    except IndexError as err:
        assert str(err) == "hàng đợi rỗng"
        da_bao_loi = True
    assert da_bao_loi is True


def test_queue_mot_phan_tu_va_them_lai():
    """Lấy hết phần tử cuối phải đặt head = tail = None để lần enqueue sau vẫn đúng."""
    q = LinkedQueue()
    q.enqueue("51K-111.11")
    assert q.size() == 1
    assert q.peek() == "51K-111.11"
    assert q.dequeue() == "51K-111.11"
    assert q.is_empty() is True
    assert q.head is None
    assert q.tail is None
    assert q.size() == 0

    # Thêm lại sau khi đã lấy hết
    q.enqueue("30A-222.22")
    q.enqueue("30A-333.33")
    assert q.size() == 2
    assert q.to_list() == ["30A-222.22", "30A-333.33"]
    assert q.dequeue() == "30A-222.22"
    assert q.dequeue() == "30A-333.33"
    assert q.head is None and q.tail is None


def test_queue_roi_hang_tat_ca_vi_tri():
    """Kiểm tra roi_hang ở 4 vị trí: duy nhất, đầu, giữa, cuối và phần tử không tồn tại."""
    # Trường hợp phần tử duy nhất
    q = LinkedQueue()
    q.enqueue("A")
    assert q.roi_hang("A") is True
    assert q.is_empty() is True
    assert q.head is None and q.tail is None and q.size() == 0
    q.enqueue("B")
    assert q.to_list() == ["B"] and q.size() == 1

    # Trường hợp xoá đầu, xoá cuối rồi enqueue tiếp để kiểm tra tail
    q2 = LinkedQueue()
    for x in ["A", "B", "C", "D"]:
        q2.enqueue(x)
    assert q2.roi_hang("A") is True
    assert q2.to_list() == ["B", "C", "D"] and q2.size() == 3
    assert q2.roi_hang("D") is True
    assert q2.to_list() == ["B", "C"] and q2.size() == 2
    assert q2.tail.value == "C"
    q2.enqueue("E")
    assert q2.to_list() == ["B", "C", "E"] and q2.size() == 3

    # Trường hợp xoá không tồn tại
    assert q2.roi_hang("Z") is False
    assert q2.to_list() == ["B", "C", "E"] and q2.size() == 3


def test_queue_roi_hang_chi_bo_node_dau_tien():
    """Nếu có giá trị trùng, roi_hang chỉ bỏ node đầu tiên gặp được."""
    q = LinkedQueue()
    for x in ["A", "B", "A"]:
        q.enqueue(x)
    assert q.roi_hang("A") is True
    assert q.to_list() == ["B", "A"]
    assert q.size() == 2


def test_stack_rong_ngoai_le_va_clear():
    """Ngăn xếp rỗng báo đúng IndexError; push/peek/pop đúng LIFO; clear đưa về rỗng O(1)."""
    s = LinkedStack()
    assert s.is_empty() is True
    assert s.size() == 0

    for ham in (s.pop, s.peek):
        da_bao_loi = False
        try:
            ham()
        except IndexError as err:
            assert str(err) == "ngăn xếp rỗng"
            da_bao_loi = True
        assert da_bao_loi is True

    s.push("X")
    s.push("Y")
    assert s.peek() == "Y"
    assert s.size() == 2
    s.clear()
    assert s.is_empty() is True
    assert s.head is None
    assert s.size() == 0

    # Vẫn hoạt động bình thường sau khi clear
    s.push("Z")
    assert s.pop() == "Z"
    assert s.is_empty() is True


def test_lich_dat_trung_va_huy_khong_co():
    """Đặt trùng báo ValueError; huỷ xe không có trả False và không làm mất ngăn xếp làm lại."""
    lich = LichSac()
    lich.dat_lich("51K-111.11")

    da_bao_loi = False
    try:
        lich.dat_lich("51K-111.11")
    except ValueError as err:
        assert str(err) == "Xe đã có lịch sạc"
        da_bao_loi = True
    assert da_bao_loi is True
    assert lich.ds_lich == ["51K-111.11"]

    # Hoàn tác rồi huỷ một xe không tồn tại: _lam_lai vẫn phải còn nguyên
    assert lich.hoan_tac() == "51K-111.11"
    assert lich.huy_lich("30A-999.99") is False
    assert lich.lam_lai() == "51K-111.11"
    assert lich.ds_lich == ["51K-111.11"]


def test_lich_huy_hoan_tac_va_lam_lai_dung_vi_tri():
    """Hoàn tác thao tác huỷ ở đầu, giữa, cuối đều phải khôi phục đúng vị trí ban đầu."""
    lich = LichSac()
    for bs in ["51K-111.11", "51K-222.22", "51K-333.33"]:
        lich.dat_lich(bs)

    assert lich.huy_lich("51K-222.22") is True
    assert lich.ds_lich == ["51K-111.11", "51K-333.33"]

    assert lich.huy_lich("51K-333.33") is True
    assert lich.ds_lich == ["51K-111.11"]

    assert lich.hoan_tac() == "51K-333.33"
    assert lich.ds_lich == ["51K-111.11", "51K-333.33"]

    assert lich.hoan_tac() == "51K-222.22"
    assert lich.ds_lich == ["51K-111.11", "51K-222.22", "51K-333.33"]

    assert lich.lam_lai() == "51K-222.22"
    assert lich.ds_lich == ["51K-111.11", "51K-333.33"]


def test_lich_thao_tac_moi_xoa_lam_lai_va_rong():
    """Hoàn tác/làm lại khi rỗng trả None; thao tác mới thành công sau hoàn tác xoá sạch _lam_lai."""
    lich = LichSac()
    assert lich.hoan_tac() is None
    assert lich.lam_lai() is None

    lich.dat_lich("51K-111.11")
    lich.dat_lich("51K-222.22")
    assert lich.hoan_tac() == "51K-222.22"
    assert lich.ds_lich == ["51K-111.11"]

    # Đặt xe mới thành công -> không thể làm lại thao tác cũ nữa
    lich.dat_lich("51K-444.44")
    assert lich.lam_lai() is None
    assert lich.ds_lich == ["51K-111.11", "51K-444.44"]

    # Hoàn tác rồi huỷ thành công -> cũng phải xoá sạch _lam_lai
    assert lich.hoan_tac() == "51K-444.44"
    assert lich.huy_lich("51K-111.11") is True
    assert lich.lam_lai() is None
    assert lich.ds_lich == []
