players = [ # Danh sách thông tin các cầu thủ
    {
    "id": "CT007",
    "player_name": "Nguyen Quang Hai",
    "matches": 10,
    "goals": 5,
    "assists": 4,
    "point": 33,
    "ranking": "Trụ cột đội bóng"
}
    ]

def list_players(): # Hàm hiển thị danh sách cầu thủ
    print("=== CHỨC NĂNG 1: HIỂN THỊ DANH SÁCH CẦU THỦ ===")
    for player in players:
        print(f"""ID: {player["id"]} - Tên: {player["player_name"]}
Số trận đấu: {player["matches"]} | Số bàn thắng: {player["goals"]} | Số kiến tạo: {player["assists"]}
=> Hiệu suất: {player["point"]} điểm - Phong độ: {player["ranking"]}""")
    print("=" * 45)
    
def calc_point(): # Hàm tính hiệu suất cầu thủ
    for stat in players:
        stat["point"] = stat["matches"] * 1 + stat["assists"] * 2 + stat["goals"] * 3
        
def order_by_ranking(): # Hàm phân loại cầu thủ
    for stats in players:
        if stats["point"] >= 50:
            stats["ranking"] = "Ngôi sao đẳng cấp"
        elif stats["point"] >= 30:
            stats["ranking"] = "Trụ cột đội bóng"
        elif stats["point"] >= 15:
            stats["ranking"] = "Dự bị chiến lược"
        else:
            stats["ranking"] = "Cần thanh lý / Cho mượn"
            
def add_new_player(players): # Hàm thêm mới cầu thủ
    while True:
        new_id = input("Nhập ID cho cầu thủ mới: ").strip().upper()
        valid_id = True
        for value in players:
            if new_id == value["id"]:
                print("ID không hợp lệ hoặc đã tồn tại. Vui lòng nhập lại.")
                valid_id = False
                break
            if valid_id and new_id != "":
                break
        
        while True:
            new_name = input("Nhập tên cầu thủ mới: ").strip().title()
            if new_name == "" or new_name.isdigit():
                print("Tên cầu thủ không hợp lệ. Vui lòng nhập lại.")
                continue
            break
        
        while True:
            add_player_matches = input("Nhập số trận đấu của cầu thủ mới: ")
            if add_player_matches == "" or not add_player_matches.isdigit():
                print("Số trận đấu cầu thủ không hợp lệ. Vui lòng nhập lại.")
                continue
            break
        
        while True:
            add_player_goals = input("Nhập số bàn thắng của cầu thủ mới: ")
            if add_player_goals == "" or not add_player_goals.isdigit():
                print("Số bàn thắng cầu thủ không hợp lệ. Vui lòng nhập lại.")
                continue
            break
        
        while True:
            add_player_assists = input("Nhập số kiến tạo của cầu thủ mới: ")
            if add_player_assists == "" or not add_player_assists.isdigit():
                print("Số kiến tạo cầu thủ không hợp lệ. Vui lòng nhập lại.")
                continue
            break
        
        point = int(add_player_matches) * 1 + int(add_player_assists) * 2 + int(add_player_goals) * 3
        ranking = ""
        if point >= 50:
            ranking = "Ngôi sao đẳng cấp"
        elif point >= 30:
            ranking = "Trụ cột đội bóng"
        elif point >= 15:
            ranking = "Dự bị chiến lược"
        else:
            ranking = "Cần thanh lý / Cho mượn"
        
        players.append({
            "id": new_id,
            "player_name": new_name,
            "matches": int(add_player_matches),
            "goals": int(add_player_goals),
            "assists": int(add_player_assists),
            "point": point,
            "ranking": ranking
        })
        print(f"Thêm cầu thủ {new_name} thành công!")
        break
        
def fix_info(): # Hàm cập nhật thông tin và chỉ số cầu thủ
    while True:
        find_id = input("Nhập ID cầu thủ cần cập nhật thông tin: ").strip().upper()
        if find_id == "":
            print("ID không được để trống!!!\nVui lòng nhập lại")
            continue
        
        player_found = None
        for player in players:
            if player["id"] == find_id:
                player_found = player
                break
        
        if player_found is None:
            print(f"Không tìm thấy cầu thủ có ID: {find_id}")
            return
        
        print(f"Cập nhật thông tin cho: {player_found['player_name']}")
        
        while True:
            new_matches_str = input("Nhập lại thông tin số trận đấu: ").strip()
            if new_matches_str == "" or not new_matches_str.isdigit():
                print("Số trận đấu phải là số nguyên dương. Vui lòng nhập lại.")
                continue
            new_matches = int(new_matches_str)
            break
        
        while True:
            new_goals_str = input("Nhập lại thông tin số bàn thắng: ").strip()
            if new_goals_str == "" or not new_goals_str.isdigit():
                print("Số bàn thắng phải là số nguyên dương. Vui lòng nhập lại.")
                continue
            new_goals = int(new_goals_str)
            break
        
        while True:
            new_assists_str = input("Nhập lại thông tin số kiến tạo: ").strip()
            if new_assists_str == "" or not new_assists_str.isdigit():
                print("Số kiến tạo phải là số nguyên dương. Vui lòng nhập lại.")
                continue
            new_assists = int(new_assists_str)
            break
        
        # Cập nhật thông tin
        player_found["matches"] = new_matches
        player_found["goals"] = new_goals
        player_found["assists"] = new_assists
        
        # Tính lại điểm
        player_found["point"] = new_matches * 1 + new_assists * 2 + new_goals * 3
        
        # Cập nhật ranking
        if player_found["point"] >= 50:
            player_found["ranking"] = "Ngôi sao đẳng cấp"
        elif player_found["point"] >= 30:
            player_found["ranking"] = "Trụ cột đội bóng"
        elif player_found["point"] >= 15:
            player_found["ranking"] = "Dự bị chiến lược"
        else:
            player_found["ranking"] = "Cần thanh lý / Cho mượn"
        
        print(f"Cập nhật thông tin cho {player_found['player_name']} thành công!")
        break

def delete_player(): # Hàm xóa cầu thủ
    while True:
        find_id = input("Nhập ID cầu thủ cần xóa: ").strip().upper()
        if find_id == "":
            print("ID không được để trống!!!\nVui lòng nhập lại")
            continue
        
        player_found = None
        for i, player in enumerate(players):
            if player["id"] == find_id:
                player_found = (i, player)
                break
        
        if player_found is None:
            print(f"Không tìm thấy cầu thủ có ID: {find_id}")
            return
        
        confirm = input(f"Bạn có chắc muốn xóa {player_found[1]['player_name']} khỏi danh sách? (Y/N): ").strip().upper()
        if confirm == "Y":
            deleted_name = players.pop(player_found[0])["player_name"]
            print(f"Đã xóa cầu thủ {deleted_name} khỏi danh sách!")
        else:
            print("Hủy bỏ thao tác xóa.")
        break

def search_player(): # Hàm tìm kiếm cầu thủ
    while True:
        keyword = input("Nhập ID hoặc tên cầu thủ cần tìm: ").strip().upper()
        if keyword == "":
            print("Vui lòng nhập ID hoặc tên cầu thủ!")
            continue
        
        found_players = []
        for player in players:
            if keyword == player["id"] or keyword in player["player_name"].upper():
                found_players.append(player)
        
        if len(found_players) == 0:
            print(f"Không tìm thấy cầu thủ nào với từ khóa: {keyword}")
        else:
            print(f"=== KẾT QUẢ TÌM KIẾM: {len(found_players)} cầu thủ ===")
            for player in found_players:
                print(f"""ID: {player["id"]} - Tên: {player["player_name"]}
Số trận đấu: {player["matches"]} | Số bàn thắng: {player["goals"]} | Số kiến tạo: {player["assists"]}
=> Hiệu suất: {player["point"]} điểm - Phong độ: {player["ranking"]}""")
            print("=" * 45)
        break

def statistics(): # Hàm thống kê phân loại phong độ
    print("=== THỐNG KÊ PHÂN LOẠI PHONG ĐỘ ===")
    categories = {
        "Ngôi sao đẳng cấp": 0,
        "Trụ cột đội bóng": 0,
        "Dự bị chiến lược": 0,
        "Cần thanh lý / Cho mượn": 0
    }
    
    for player in players:
        categories[player["ranking"]] += 1
    
    for category, count in categories.items():
        print(f"{category}: {count} cầu thủ")
    print("=" * 45)

def auto_ranking(): # Hàm đánh giá phong độ tự động    
    for player in players:
        # Tính lại điểm
        player["point"] = player["matches"] * 1 + player["assists"] * 2 + player["goals"] * 3
        
        # Cập nhật ranking dựa trên điểm
        if player["point"] >= 50:
            player["ranking"] = "Ngôi sao đẳng cấp"
        elif player["point"] >= 30:
            player["ranking"] = "Trụ cột đội bóng"
        elif player["point"] >= 15:
            player["ranking"] = "Dự bị chiến lược"
        else:
            player["ranking"] = "Cần thanh lý / Cho mượn"
    
    print("Đánh giá phong độ tự động hoàn tất!")
    calc_point()  # Cập nhật điểm cho tất cả
    order_by_ranking()  # Cập nhật ranking cho tất cả        
        
if __name__ == "__main__":
    while True:
        print("""======= HỆ THỐNG QUẢN LÝ CẦU THỦ =======
    [1]. Hiển thị danh sách cầu thủ
    [2]. Tiếp nhận cầu thủ mới
    [3]. Cập nhật thông tin và chỉ số
    [4]. Xóa cầu thủ (Thanh lý hợp đồng)
    [5]. Tìm kiếm cầu thủ
    [6]. Thống kê phân loại phong độ
    [7]. Thoát chương trình
    =========================================""")
        choice = input("Chọn chức năng (1-7): ")
        print("")
        
        match choice:
            case "1":
                list_players()
                print("")
                continue
            
            case "2":
                add_new_player(players)
                print("")
                continue
            
            case "3":
                fix_info()
                print("")
                continue
            
            case "4":
                delete_player()
                print("")
                continue
            
            case "5":
                search_player()
                print("")
                continue
            
            case "6":
                statistics()
                print("")
                continue
            
            case "7":
                print("Đã thoát chương trình!!!\nXin chào và hẹn gặp lại.")
                print("")
                break
            
            case _:
                print("Lựa chọn chức năng không phù hợp.\nVui lòng chọn lại chức năng khác (1-8)")