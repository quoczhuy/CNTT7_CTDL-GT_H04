"""Mục 4.3 và 4.4: danh sách lịch sửa chữa trong ngày, có nút Hoàn tác và Làm lại."""


class ArrayStack:
    """Có sẵn. Ngăn xếp cài bằng list (thêm, lấy ở cuối list)."""

    def __init__(self):
        self._items = []

    def push(self, value):
        self._items.append(value)

    def pop(self):
        if not self._items:
            raise IndexError("ngăn xếp rỗng")
        return self._items.pop()

    def peek(self):
        if not self._items:
            raise IndexError("ngăn xếp rỗng")
        return self._items[-1]

    def is_empty(self):
        return len(self._items) == 0

    def size(self):
        return len(self._items)


class LichSua:
    def __init__(self):
        self.ds_sua = []              # mã phiếu sửa theo thứ tự đặt trong lịch sửa chữa
        self._lich_su = ArrayStack()   # các thao tác đã làm, thao tác gần nhất ở đỉnh
        self._lam_lai = ArrayStack()   # Mục 4.4: các thao tác vừa hoàn tác, chờ làm lại

    def dat_sua(self, ma_phieu):
        """Có sẵn phần đặt lịch (làm mẫu cho Mục 4.3): thêm mã phiếu sửa vào cuối danh sách, ghi ("dat", ma_phieu).
        Dòng HOAN_THIEN bên dưới thuộc Mục 4.4: xoá hết các thao tác đang chờ làm lại."""
        if ma_phieu in self.ds_sua:
            raise ValueError("Mã phiếu đã trong danh sách")
        self.ds_sua.append(ma_phieu)
        self._lich_su.push(("dat",ma_phieu))
        self._lam_lai.clear()
        

    def huy_sua(self, ma_phieu):
        """Huỷ lần xuất hiện đầu tiên của ma_phieu, ghi ("huy", ma_phieu, vi_tri), trả True.
        Không có thì trả False, không ghi gì.
        Mục 4.4: huỷ thành công thì xoá hết các thao tác đang chờ làm lại."""
        try:
             vi_tri = self.ds_sua.index(ma_phieu)
        except ValueError:
             return False
        self.ds_sua.pop(vi_tri)
        self._lich_su.push(("huy",vi_tri,ma_phieu))
        self._lam_lai.clear()
        return True

    def hoan_tac(self):
        """Bỏ thao tác gần nhất, đưa danh sách về trạng thái trước thao tác đó, trả về mã phiếu sửa.
        Không có thao tác nào thì trả None.
        Mục 4.4: đẩy bộ thao tác vừa bỏ vào _lam_lai."""
        if self._lich_su.is_empty():
             return None
        thao_tac = self._lich_su.pop()
        if thao_tac[0] == "dat":
             _, ma_phieu = thao_tac
             self.ds_sua.pop()
        else:
            _, ma_phieu, vi_tri = thao_tac
            self.ds_sua.insert(vi_tri,ma_phieu)
            self._lam_lai.push(thao_tac)
            return ma_phieu


    def lam_lai(self):
        """Mục 4.4. Làm lại thao tác ở đỉnh _lam_lai trực tiếp trên ds_sua (không gọi dat_sua, huy_sua),
        đẩy chính bộ đó vào _lich_su một lần, trả về mã phiếu sửa. _lam_lai rỗng thì trả None."""
        if self._lam_lai.is_empty():
             return None
        thao_tac = self._lam_lai.pop()
        if thao_tac[0] == "dat":
             _, ma_phieu = thao_tac
             self.ds_sua.append(ma_phieu)
        else:
             _, ma_phieu, vi_tri = thao_tac
             self.ds_sua.pop(vi_tri)
             self._lich_su.push(thao_tac)
             return ma_phieu
        








    
    
            






  


       
