
# Mức phạt: 1000 x (5 + 1) = 6000
MUC_PHAT = 6000

# Danh sách thiết bị
thiet_bi = [
    {"ma": "TB01", "ten": "Máy chiếu",
     "nguoi_muon": None, "so_ngay": 0},

    {"ma": "TB02", "ten": "Arduino Kit",
     "nguoi_muon": None, "so_ngay": 0},

    {"ma": "TB03", "ten": "Webcam",
     "nguoi_muon": None, "so_ngay": 0}
]


# 1. Chức năng mượn thiết bị
def muon_thiet_bi(ma_tb, ma_sv, so_ngay):
    for tb in thiet_bi:
        if tb["ma"] == ma_tb:

            # Kiểm tra thiết bị đã có người mượn chưa
            if tb["nguoi_muon"] is not None:
                return False

            # Lưu thông tin người mượn
            tb["nguoi_muon"] = ma_sv
            tb["so_ngay"] = so_ngay

            return True

    # Không tìm thấy thiết bị
    return False


# 2. Chức năng xem thiết bị đang được mượn
def xem_dang_muon():
    dem = 0

    for tb in thiet_bi:
        if tb["nguoi_muon"] is not None:
            print("Mã thiết bị:", tb["ma"])
            print("Tên thiết bị:", tb["ten"])
            print("Người mượn:", tb["nguoi_muon"])
            print("Số ngày mượn:", tb["so_ngay"])
            print("----------------------")

            dem += 1

    return dem


# 3. Chức năng trả thiết bị
def tra_thiet_bi(ma_tb, so_ngay_giu):
    for tb in thiet_bi:
        if tb["ma"] == ma_tb:

            # Kiểm tra thiết bị đã được mượn chưa
            if tb["nguoi_muon"] is None:
                return -1

            # Tính số ngày quá hạn
            so_ngay_tre = so_ngay_giu - tb["so_ngay"]

            if so_ngay_tre < 0:
                so_ngay_tre = 0

            # Tính tiền phạt
            tien_phat = so_ngay_tre * MUC_PHAT

            # Cập nhật trạng thái thiết bị sau khi trả
            tb["nguoi_muon"] = None
            tb["so_ngay"] = 0

            return tien_phat

    # Không tìm thấy thiết bị
    return -1


