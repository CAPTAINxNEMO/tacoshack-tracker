from dotenv import load_dotenv
from os import getenv
from mysql.connector import connect

load_dotenv()

conn = connect(
    host = "localhost",
    user = getenv("MYSQL_USER"),
    password = getenv("MYSQL_PASS"),
    database = "tacoshack_tracker"
)

cursor_object = conn.cursor(dictionary = True)

cursor_object.execute("SELECT * FROM stadium_shack")
stadium_data = cursor_object.fetchall()

lowest_cpb = min(row["COST_PER_BOOST"] for row in stadium_data if row["COST_PER_BOOST"] is not None and row["STATUS"] == 0) # type: ignore
lowest_items = [row for row in stadium_data if row["COST_PER_BOOST"] == lowest_cpb and row["STATUS"] == 0] # type: ignore
next_best_buy = max(lowest_items, key = lambda x: x["BOOST"]) if lowest_items else "" # type: ignore

print(f"Next Best Buy in Stadium Shack:\n{next_best_buy}")

stadium_spent = sum(row["COST"] for row in stadium_data if row["STATUS"] == 1) # type: ignore
stadium_cost = sum(row["COST"] for row in stadium_data) # type: ignore
progress = (stadium_spent / stadium_cost) * 100 if stadium_cost > 0 else 0
print(f"Stadium Shack Completion: {progress:.5f}%")

cursor_object.close()
conn.close()
