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
    # Tim lop cu va lop moi
    lop_cu_obj = None
    lop_moi_obj = None

    for l in lop:
        if l["ma"] == lop_cu:
            lop_cu_obj = l
        if l["ma"] == lop_moi:
            lop_moi_obj = l

    # Kiem tra hai lop co ton tai khong
    if lop_cu_obj is None or lop_moi_obj is None:
        return False

    # Kiem tra sinh vien co trong lop cu khong
    if ma_sv not in lop_cu_obj["ds_sv"]:
        return False

    # Kiem tra sinh vien da co trong lop moi chua
    if ma_sv in lop_moi_obj["ds_sv"]:
        return False

    # Kiem tra lop moi con cho khong
    if len(lop_moi_obj["ds_sv"]) >= lop_moi_obj["si_so"]:
        return False

    # Thuc hien chuyen lop
    lop_cu_obj["ds_sv"].remove(ma_sv)
    lop_moi_obj["ds_sv"].append(ma_sv)

    return True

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

print("\nKIEM TRA CAC TRUONG HOP CHUYEN LOP:")
   
 print("\nKIEM TRA CHUYEN LOP:")

print("SV001 chuyen tu L01 sang L02:",
      chuyen_lop("SV001", "L01", "L02"))

print("SV002 chuyen tu L01 sang L03:",
      chuyen_lop("SV002", "L01", "L03"))

print("SV999 chuyen tu L01 sang L02:",
      chuyen_lop("SV999", "L01", "L02"))

print("SV001 chuyen tu L99 sang L02:",
      chuyen_lop("SV001", "L99", "L02"))
print("SV001 chuyen tu L02 sang L03:",
      chuyen_lop("SV001", "L02", "L03"))

print("SV002 chuyen tu L03 sang L02:",
      chuyen_lop("SV002", "L03", "L02"))
