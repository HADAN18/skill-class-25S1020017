HOC_PHI = 80000

lop = [
    {"ma": "L01", "ten": "Kỹ năng thuyết trình", "si_so": 2, "ds_sv": []},
    {"ma": "L02", "ten": "Tiếng Anh giao tiếp", "si_so": 3, "ds_sv": []},
    {"ma": "L03", "ten": "Thiết kế đồ họa", "si_so": 2, "ds_sv": []},
]

def dang_ky(ma_lop, ma_sv):
    for l in lop:
        if l["ma"] == ma_lop:
            if len(l["ds_sv"]) >= l["si_so"]:
                return False

            if ma_sv in l["ds_sv"]:
                return False

            l["ds_sv"].append(ma_sv)
            return True

    return False

def xem_lop():
    tong_hoc_phi = 0

    for l in lop:
        so_sv = len(l["ds_sv"])

        print("Mã lớp:", l["ma"])
        print("Tên lớp:", l["ten"])
        print("Số sinh viên:", so_sv)
        print("Sĩ số tối đa:", l["si_so"])
        print("--------------------")

        tong_hoc_phi += so_sv * HOC_PHI

    return tong_hoc_phi

def chuyen_lop(ma_sv, lop_cu, lop_moi):
    pass

print(dang_ky("L01", "SV001"))
print(dang_ky("L01", "SV001"))
print(dang_ky("L99", "SV002"))


if __name__ == "__main__":

    print("Đăng ký lớp kỹ năng")
    print("Kiem tra dang ky:")
    print("SV001 dang ky L01:", dang_ky("L01", "SV001"))
    print("SV002 dang ky L01:", dang_ky("L01", "SV002"))
    print("SV003 dang ky L01:", dang_ky("L01", "SV003"))

    print("Danh sach lop:")
    tong = xem_lop()
    print("Tong hoc phi:", tong)

    print("Kiểm tra tổng học phí:")
    tong = xem_lop()
    print("Tổng học phí cần thu:", tong)