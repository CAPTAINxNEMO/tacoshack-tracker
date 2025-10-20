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
cursor_object.execute("SELECT * FROM taco_shack")

data = cursor_object.fetchall()

for row in data:
    print("Category   : ", row["category"]) # type: ignore
    print("Name       : ", row["name"]) # type: ignore
    print("Boost      : ", row["boost"]) # type: ignore
    print("Index      : ", row["item_num"]) # type: ignore
    print("Status     : ", "✅" if row["status"] else "❌") # type: ignore
    print("Cost       : ", row["cost"]) # type: ignore
    print("Cost/Boost : ", row["cost_per_boost"]) # type: ignore
    print("Expansion  : ", row["expansion"]) # type: ignore
    print("==============================")

total_cost = sum(row["cost"] for row in data if row["status"] == 1) # type: ignore
print("Total Cost of Owned Items: ", total_cost)

cursor_object.close()
conn.close()
