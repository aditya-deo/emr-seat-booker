def main():
    get_employee_seat_number("05", "01")

if __name__ == "__main__":
    main()

def get_employee_seat_number(employee_id, team_id):
    seatMap = get_seat_map()
    if team_id in seatMap and employee_id in seatMap[team_id]:
        return seatMap[team_id][employee_id]
    elif team_id in seatMap:
        return closest_seat_to_team(team_id)
    else:
        return farthest_seat_from_all_teams()
    
def closest_seat_to_team(team_id):
    seatMap = get_seat_map()
    return None

def farthest_seat_from_all_teams():
    seatMap = get_seat_map()
    return None

def get_seat_map():
    return {
        #team_id: {employee_id: seat_id}
        "01": {
            "01": "1.101",
            "02": "1.102",
        },
        "02": {
            "03": "2.201",
            "04": "2.202",
        },
    }

class Seat:
    def __init__(self, seat_id, x, y, z):
        self.seat_id = seat_id
        self.x = x
        self.y = y
        self.z = z # floor
        self.occupied = False

class Employee:
    def __init__(self, employee_id, team_id):
        self.employee_id = employee_id
        self.team_id = team_id
        self.seat_id = None