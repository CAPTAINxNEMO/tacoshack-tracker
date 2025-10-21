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

taco_cost = sum(row["COST"] for row in taco_data if row["STATUS"] == 1) # type: ignore
print(f"Total Cost of Owned Items         : {taco_cost}")
taco_boost = sum(row["BOOST"] for row in taco_data if row["BOOST"] is not None and row["STATUS"] == 1) # type: ignore
print(f"Total Boost of Owned Items        : {taco_boost}")
taco_count = sum(1 for row in taco_data if row["STATUS"] == 1) # type: ignore
print(f"Total Number of Owned Items       : {taco_count}")

print("==============================")

mall_cost = sum(row["COST"] for row in mall_data if row["STATUS"] == 1) # type: ignore
print(f"Total Cost of Owned Items         : {mall_cost}")
mall_boost = sum(row["BOOST"] for row in mall_data if row["BOOST"] is not None and row["STATUS"] == 1) # type: ignore
print(f"Total Boost of Owned Items        : {mall_boost}")
mall_count = sum(1 for row in mall_data if row["STATUS"] == 1) # type: ignore
print(f"Total Number of Owned Items       : {mall_count}")

print("==============================")

total_cost = taco_cost + mall_cost
print(f"Grand Total Cost of Owned Items   : {total_cost}")
total_boost = taco_boost + mall_boost
print(f"Grand Total Boost of Owned Items  : {total_boost}")
total_count = taco_count + mall_count
print(f"Grand Total Number of Owned Items : {total_count}")

cursor_object.close()
conn.close()
