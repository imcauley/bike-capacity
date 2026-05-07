import requests
import sqlite3

DATA_URL = "https://tor.publicbikesystem.net/ube/gbfs/v1/en/station_status"
DB_URL = "data.db"

def get_data():
    resp = requests.get(DATA_URL)
    time = resp.json()["last_updated"]
    data = resp.json()["data"]["stations"]
    
    formatted = []
    for station in data:
        s_id = station["station_id"]
        bikes = station["num_bikes_available"]
        docks = station["num_docks_available"]
        formatted.append((s_id, bikes, docks, time))

    return formatted

def write_data(station_data):
    con = sqlite3.connect(DB_URL)
    cur = con.cursor()
    cur.executemany("insert into capacity(station_id, bikes, docks, time) values (?,?,?,?)", station_data)
    con.commit()
    con.close()

if __name__ == "__main__":
    d = get_data()
    write_data(d)
