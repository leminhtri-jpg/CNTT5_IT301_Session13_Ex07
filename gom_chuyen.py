"""Gom chuyến đi Xanh SM theo quận cho bảng điều phối khung giờ cao điểm."""


def group_by_district(trips, districts):
    # Mỗi quận có một list riêng, kể cả khi chưa có chuyến.
    groups = {district: [] for district in districts}

    for code, district in trips:
        if district in groups:
            groups[district].append(code)
        else:
            # Chỉ tạo nhóm "Khác" khi gặp chuyến ngoài danh sách đầu tiên.
            groups.setdefault("Khác", []).append(code)

    return groups


def busiest(groups):
    best_district = None
    max_count = -1

    for district, codes in groups.items():
        count = len(codes)
        # Giữ quận đứng trước khi bằng số chuyến.
        if count > max_count:
            best_district = district
            max_count = count

    return best_district


if __name__ == "__main__":
    trips = [("CX101", "Ba Đình"), ("CX102", "Cầu Giấy"), ("CX103", "Ba Đình"), ("CX104", "Long Biên"),
             ("CX105", "Cầu Giấy"), ("CX106", "Ba Đình"), ("CX107", "Gia Lâm")]
    groups = group_by_district(trips, ["Ba Đình", "Cầu Giấy", "Hai Bà Trưng"])
    for district in groups:
        print(district, "->", groups[district])
    print("Đông nhất:", busiest(groups))
