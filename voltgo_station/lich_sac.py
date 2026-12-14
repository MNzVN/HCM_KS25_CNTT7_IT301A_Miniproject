"""Quản lý lịch sạc và lịch sử hoàn tác/làm lại bằng hai LinkedStack."""
from ctdl import LinkedStack


class LichSac:
    def __init__(self):
        self.ds_lich = []
        self._lich_su = LinkedStack()
        self._lam_lai = LinkedStack()

    def dat_lich(self, bien_so):
        if bien_so in self.ds_lich:
            raise ValueError("Xe đã có lịch sạc")
        self.ds_lich.append(bien_so)
        self._lich_su.push(("dat", bien_so))
        # Một thao tác mới tạo nhánh lịch sử mới, vì vậy xóa lịch sử redo.
        self._lam_lai.clear()

    def huy_lich(self, bien_so):
        try:
            vi_tri = self.ds_lich.index(bien_so)
        except ValueError:
            return False
        self.ds_lich.pop(vi_tri)
        self._lich_su.push(("huy", bien_so, vi_tri))
        self._lam_lai.clear()
        return True

    def hoan_tac(self):
        if self._lich_su.is_empty():
            return None
        thao_tac = self._lich_su.pop()
        loai = thao_tac[0]
        bien_so = thao_tac[1]
        if loai == "dat":
            # Hoàn tác đặt lịch: bỏ xe đã thêm.
            self.ds_lich.remove(bien_so)
        else:  # "huy"
            # Hoàn tác hủy: chèn xe về đúng vị trí cũ.
            vi_tri = thao_tac[2]
            self.ds_lich.insert(vi_tri, bien_so)
        self._lam_lai.push(thao_tac)
        return bien_so

    def lam_lai(self):
        if self._lam_lai.is_empty():
            return None
        thao_tac = self._lam_lai.pop()
        loai = thao_tac[0]
        bien_so = thao_tac[1]
        if loai == "dat":
            self.ds_lich.append(bien_so)
        else:  # "huy"
            vi_tri = thao_tac[2]
            # Xóa đúng xe tại vị trí đã lưu; fallback theo giá trị để an toàn.
            if 0 <= vi_tri < len(self.ds_lich) and self.ds_lich[vi_tri] == bien_so:
                self.ds_lich.pop(vi_tri)
            else:
                self.ds_lich.remove(bien_so)
        self._lich_su.push(thao_tac)
        return bien_so
