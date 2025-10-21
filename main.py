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
taco_data = cursor_object.fetchall()

cursor_object.execute("SELECT * FROM mall_shack")
mall_data = cursor_object.fetchall()

cursor_object.execute("SELECT * FROM beach_shack")
beach_data = cursor_object.fetchall()

cursor_object.execute("SELECT * FROM stadium_shack")
stadium_data = cursor_object.fetchall()

# for row in taco_data:
#     print("Category   : ", row["CATEGORY"]) # type: ignore
#     print("Name       : ", row["NAME"]) # type: ignore
#     print("Boost      : ", row["BOOST"]) # type: ignore
#     print("Index      : ", row["ITEM_NUM"]) # type: ignore
#     print("Status     : ", "✅" if row["STATUS"] else "❌") # type: ignore
#     print("Cost       : ", row["COST"]) # type: ignore
#     print("Cost/Boost : ", row["COST_PER_BOOST"]) # type: ignore
#     print("Expansion  : ", row["EXPANSION"]) # type: ignore
#     print("==============================")

print("Taco Shack Summary")
taco_cost = sum(row["COST"] for row in taco_data if row["STATUS"] == 1) # type: ignore
print(f"Total Cost of Owned Items         : {taco_cost}")
taco_boost = sum(row["BOOST"] for row in taco_data if row["BOOST"] is not None and row["STATUS"] == 1) # type: ignore
print(f"Total Boost of Owned Items        : {taco_boost}")
taco_count = sum(1 for row in taco_data if row["STATUS"] == 1) # type: ignore
print(f"Total Number of Owned Items       : {taco_count}")

print("==============================")

print("Mall Shack Summary")
mall_cost = sum(row["COST"] for row in mall_data if row["STATUS"] == 1) # type: ignore
print(f"Total Cost of Owned Items         : {mall_cost}")
mall_boost = sum(row["BOOST"] for row in mall_data if row["BOOST"] is not None and row["STATUS"] == 1) # type: ignore
print(f"Total Boost of Owned Items        : {mall_boost}")
mall_count = sum(1 for row in mall_data if row["STATUS"] == 1) # type: ignore
print(f"Total Number of Owned Items       : {mall_count}")

print("==============================")

print("Beach Shack Summary")
beach_cost = sum(row["COST"] for row in beach_data if row["STATUS"] == 1) # type: ignore
print(f"Total Cost of Owned Items         : {beach_cost}")
beach_boost = sum(row["BOOST"] for row in beach_data if row["BOOST"] is not None and row["STATUS"] == 1) # type: ignore
print(f"Total Boost of Owned Items        : {beach_boost}")
beach_count = sum(1 for row in beach_data if row["STATUS"] == 1) # type: ignore
print(f"Total Number of Owned Items       : {beach_count}")

print("==============================")

print("Stadium Shack Summary")
stadium_cost = sum(row["COST"] for row in stadium_data if row["STATUS"] == 1) # type: ignore
print(f"Total Cost of Owned Items         : {stadium_cost}")
stadium_boost = sum(row["BOOST"] for row in stadium_data if row["BOOST"] is not None and row["STATUS"] == 1) # type: ignore
print(f"Total Boost of Owned Items        : {stadium_boost}")
stadium_count = sum(1 for row in stadium_data if row["STATUS"] == 1) # type: ignore
print(f"Total Number of Owned Items       : {stadium_count}")

print("==============================")

print("Grand Total Summary")
total_cost = taco_cost + mall_cost + beach_cost + stadium_cost
print(f"Grand Total Cost of Owned Items   : {total_cost}")
total_boost = taco_boost + mall_boost + beach_boost + stadium_boost
print(f"Grand Total Boost of Owned Items  : {total_boost}")
total_count = taco_count + mall_count + beach_count + stadium_count
print(f"Grand Total Number of Owned Items : {total_count}")

cursor_object.close()
conn.close()
