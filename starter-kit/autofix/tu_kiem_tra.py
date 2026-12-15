"""Tự kiểm tra nhanh các trường hợp cơ bản. Chạy trong thư mục autofix: python tu_kiem_tra.py
Đạt hết ở đây CHƯA CHẮC được đủ điểm: bài được chấm thêm với nhiều dữ liệu và trường hợp biên khác.
Không sửa file này.
"""


def kiem(ten, viec):
    try:
        viec()
        print("ĐẠT       ", ten)
    except Exception as loi:
        print("CHƯA ĐẠT  ", ten, "->", type(loi).__name__, loi)


def bang(nhan, mong, kq):
    assert kq == mong, f"{nhan} phải là {mong!r}, nhận được {kq!r}"


def k42():
    from hang_doi import LinkedQueue
    q = LinkedQueue()
    q.enqueue("PS-111")
    q.enqueue("PS-222")
    bang("size() sau 2 lần enqueue", 2, q.size())
    bang("dequeue() lần 1", "PS-111", q.dequeue())
    bang("size() sau 1 lần dequeue", 1, q.size())
    bang("dequeue() lần 2", "PS-222", q.dequeue())


def k43_huy():
    from lich_sua import LichSua
    lich = LichSua()
    lich.dat_sua("PS-111")
    lich.dat_sua("PS-222")
    bang("huy_sua(\"PS-111\")", True, lich.huy_sua("PS-111"))
    bang("ds_sua sau khi huỷ", ["PS-222"], lich.ds_sua)
    bang("hoan_tac()", "PS-111", lich.hoan_tac())
    bang("ds_sua sau khi hoàn tác thao tác huỷ", ["PS-111", "PS-222"], lich.ds_sua)


def k43_dat():
    from lich_sua import LichSua
    lich = LichSua()
    lich.dat_sua("PS-111")
    lich.dat_sua("PS-222")
    bang("hoan_tac()", "PS-222", lich.hoan_tac())
    bang("ds_sua sau khi hoàn tác thao tác đặt lịch", ["PS-111"], lich.ds_sua)


def k45a():
    from de_quy import tong_gio
    bang("tong_gio([2, 5, 3])", 10, tong_gio([2, 5, 3]))
    bang("tong_gio([7])", 7, tong_gio([7]))


def k45b():
    from de_quy import la_doi_xung
    bang("la_doi_xung(\"AFA\")", True, la_doi_xung("AFA"))
    bang("la_doi_xung(\"AF\")", False, la_doi_xung("AF"))


def k44_lam_lai():
    from lich_sua import LichSua
    lich = LichSua()
    lich.dat_sua("X1")
    lich.dat_sua("X2")
    bang("hoan_tac()", "X2", lich.hoan_tac())
    bang("lam_lai() sau khi hoàn tác thao tác đặt lịch", "X2", lich.lam_lai())
    bang("ds_sua sau khi làm lại", ["X1", "X2"], lich.ds_sua)
    bang("hoan_tac() ngay sau khi làm lại", "X2", lich.hoan_tac())
    bang("ds_sua sau khi hoàn tác lần nữa", ["X1"], lich.ds_sua)
    lich.dat_sua("X3")
    bang("lam_lai() sau thao tác mới dat_sua(\"X3\")", None, lich.lam_lai())
    bang("ds_sua cuối ví dụ", ["X1", "X3"], lich.ds_sua)


def k44_xen_ke():
    from lich_sua import LichSua
    lich = LichSua()
    for bs in ["X1", "X2", "X3"]:
        lich.dat_sua(bs)
    lich.huy_sua("X1")
    lich.hoan_tac()
    lich.hoan_tac()
    bang("ds_sua sau 2 lần hoàn tác", ["X1", "X2"], lich.ds_sua)
    bang("lam_lai() lần 1", "X3", lich.lam_lai())
    bang("lam_lai() lần 2 (làm lại thao tác huỷ)", "X1", lich.lam_lai())
    bang("ds_sua sau 2 lần làm lại", ["X2", "X3"], lich.ds_sua)
    bang("hoan_tac() sau khi làm lại", "X1", lich.hoan_tac())
    bang("ds_sua cuối cùng", ["X1", "X2", "X3"], lich.ds_sua)


def k46():
    from hang_doi import LinkedQueue
    q = LinkedQueue()
    for bs in ["PS-111", "PS-222", "PS-333"]:
        q.enqueue(bs)
    bang("roi_hang(\"PS-222\")", True, q.roi_hang("PS-222"))
    bang("to_list() sau khi ô tô giữa rời hàng", ["PS-111", "PS-333"], q.to_list())


print("--- PHA 1 ---")
kiem("4.2 LinkedQueue: enqueue, dequeue, size", k42)
kiem("4.3 LichSua: huy_sua rồi hoan_tac", k43_huy)
kiem("4.3 LichSua: dat_sua rồi hoan_tac", k43_dat)
kiem("4.4 LichSua: ví dụ trong đề (làm lại, hoàn tác sau khi làm lại, thao tác mới)", k44_lam_lai)
kiem("4.4 LichSua: hoàn tác, làm lại xen kẽ với thao tác huỷ", k44_xen_ke)
kiem("4.5.a tong_gio", k45a)
kiem("4.5.b la_doi_xung với 2 mã ví dụ (chưa thử mã độ dài chẵn: tự thử theo đề)", k45b)
print("--- PHA 2 ---")
kiem("4.6 roi_hang: ô tô ở giữa hàng (các trường hợp biên: chạy kiem_chung.py)", k46)
