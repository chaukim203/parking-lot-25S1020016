PHI_MOI_GIO = 7000
SUC_CHUA = 3
GIA_CO_BAN = {"xe_may": 3000, "o_to": 20000}
bai_xe = []
# mỗi xe: {"bien_so": ..., "loai": ..., "gio_vao": ...}


git commit -m "feat(gui-xe): cai dat logic them xe vao bai va kiem tra dieu kien"


def gui_xe(bien_so, loai, gio_vao):
    if not (0 <= gio_vao <= 23):
        return False
    if len(bai_xe) >= SUC_CHUA:
        return False
    if loai not in GIA_CO_BAN:
        return False
    for xe in bai_xe:
        if xe["bien_so"] == bien_so:
            return False
    bai_xe.append({
        "bien_so": bien_so,
        "loai": loai,
        "gio_vao": gio_vao,
    })
    return True


def lay_xe(bien_so, gio_ra):
    if not (0 <= gio_ra <= 23):
        return False
    for i, xe in enumerate(bai_xe):
        if xe["bien_so"] == bien_so:
            bai_xe.pop(i)
            return True
    return False


if __name__ == "__main__":
    print("Quản lý nhà gửi xe")
