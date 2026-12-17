"""Bộ test mở rộng cho các trường hợp biên – VoltGo Station."""
import pytest
from ctdl import LinkedQueue, LinkedStack
from lich_sac import LichSac
from tram_sac import TramSac, chuan_hoa_bien_so
from tien_sac import tien_sac
from ai_thong_ke import bo_phien_xong, ai_bo_phien_xong, ai_tong_kwh, ai_dem_luot


def test_queue_rong_va_loi():
    q = LinkedQueue()
    assert q.is_empty() is True
    assert q.size() == 0
    with pytest.raises(IndexError):
        q.dequeue()
    with pytest.raises(IndexError):
        q.peek()


def test_queue_roi_hang_bien():
    q = LinkedQueue()
    assert q.roi_hang("X") is False
    q.enqueue("A")
    assert q.roi_hang("A") is True
    assert q.is_empty() is True
    assert q.size() == 0
    assert q.head is None and q.tail is None

    for x in ["A", "B", "C"]:
        q.enqueue(x)
    assert q.roi_hang("C") is True
    assert q.tail.value == "B"
    assert q.size() == 2
    assert q.roi_hang("A") is True
    assert q.head.value == "B"
    assert q.size() == 1
    assert q.roi_hang("Z") is False
    assert q.size() == 1


def test_stack_rong_va_clear():
    s = LinkedStack()
    with pytest.raises(IndexError):
        s.pop()
    with pytest.raises(IndexError):
        s.peek()
    s.push(10)
    s.push(20)
    s.clear()
    assert s.is_empty() is True
    assert s.size() == 0


def test_lich_sac_bien():
    lich = LichSac()
    assert lich.hoan_tac() is None
    assert lich.lam_lai() is None
    assert lich.huy_lich("51K-999.99") is False

    lich.dat_lich("51K-111.11")
    with pytest.raises(ValueError):
        lich.dat_lich("51K-111.11")
    lich.dat_lich("51K-222.22")
    lich.hoan_tac()
    # Thao tác mới phải xoá nhánh làm lại
    lich.dat_lich("51K-333.33")
    assert lich.lam_lai() is None
    assert lich.ds_lich == ["51K-111.11", "51K-333.33"]


def test_tram_sac_chong_doi_va_gan_day():
    tram = TramSac()
    for i in range(1, 5):
        tram.xe_den(f"51K-000.0{i}", "10")
    tram.xe_den("30A-999.99", "80")
    assert tram.so_xe_cho() == (4, 1)

    # 3 ưu tiên liên tiếp rồi phải đến 1 xe thường
    assert tram.goi_xe() == "51K-000.01"
    assert tram.goi_xe() == "51K-000.02"
    assert tram.goi_xe() == "51K-000.03"
    assert tram.goi_xe() == "30A-999.99"
    assert tram.goi_xe() == "51K-000.04"
    assert tram.goi_xe() is None
    assert len(tram.gan_day) == 5


def test_tram_sac_loi_dau_vao():
    tram = TramSac()
    with pytest.raises(ValueError):
        tram.xe_den("SAI-BIEN", "50")
    with pytest.raises(ValueError):
        tram.xe_den("51K-123.45", "105")
    with pytest.raises(ValueError):
        tram.xe_den("51K-123.45", "abc")
    tram.xe_den("51K-123.45", "50")
    with pytest.raises(ValueError):
        tram.xe_den("51k-123.45", "10")


def test_tien_sac_cac_bac():
    assert tien_sac(0) == 0
    assert tien_sac(10) == 35000
    assert tien_sac(25) == 10 * 3500 + 15 * 4000
    assert tien_sac(35) == 137500
    with pytest.raises(ValueError):
        tien_sac(-5)


def test_bo_phien_xong_khong_sua_goc_va_lien_tiep():
    goc = [
        {"bien_so": "51K-111.11", "kwh": 10, "trang_thai": "xong"},
        {"bien_so": "51K-222.22", "kwh": 15, "trang_thai": "xong"},
        {"bien_so": "51K-333.33", "kwh": 20, "trang_thai": "dang_sac"},
    ]
    kq = bo_phien_xong(goc)
    assert [p["bien_so"] for p in kq] == ["51K-333.33"]
    assert len(goc) == 3  # không bị sửa
