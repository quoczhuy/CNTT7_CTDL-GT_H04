"""Mục 4.1: các hàm có sẵn của hệ thống gara AutoFix. Không sửa file này.

Mỗi ô tô là một dict, ví dụ {"ma_phieu": "PS-305", "loi": "Phanh", "gio": 2}.
n là số ô tô trong danh sách.
"""


def tim_o_to(ds_o_to, ma_phieu):
    """Trả về chỉ số của ô tô có mã phiếu sửa ma_phieu, không có thì trả None."""
    for i in range(len(ds_o_to)):
        if ds_o_to[i]["ma_phieu"] == ma_phieu:
            return i
    return None


def loc_trung(ds_o_to):
    """Trả về list mã phiếu sửa, bỏ các mã phiếu sửa bị ghi trùng, giữ thứ tự lần xuất hiện đầu tiên."""
    ket_qua = []
    for o_to in ds_o_to:
        if o_to["ma_phieu"] not in ket_qua:
            ket_qua.append(o_to["ma_phieu"])
    return ket_qua


def goi_het(ds_cho):
    """Gọi lần lượt từng ô tô ở đầu danh sách chờ vào khoang sửa cho đến khi hết ô tô."""
    da_goi = []
    while len(ds_cho) > 0:
        o_to = ds_cho.pop(0)
        da_goi.append(o_to["ma_phieu"])
    return da_goi
