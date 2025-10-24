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

print("Taco Shack Summary")
taco_cost = sum(row["COST"] for row in taco_data if row["STATUS"] == 1) # type: ignore
print(f"Total Cost of Owned Items             : {taco_cost}")
taco_boost = sum(row["BOOST"] for row in taco_data if row["STATUS"] == 1) # type: ignore
print(f"Total Boost of Owned Items            : {taco_boost}")
taco_count = sum(1 for row in taco_data if row["STATUS"] == 1) # type: ignore
print(f"Total Number of Owned Items           : {taco_count}")

print("============================================================")

cursor_object.execute("SELECT * FROM mall_shack")
mall_data = cursor_object.fetchall()

print("Mall Shack Summary")
mall_cost = sum(row["COST"] for row in mall_data if row["STATUS"] == 1) # type: ignore
print(f"Total Cost of Owned Items             : {mall_cost}")
mall_boost = sum(row["BOOST"] for row in mall_data if row["STATUS"] == 1) # type: ignore
print(f"Total Boost of Owned Items            : {mall_boost}")
mall_count = sum(1 for row in mall_data if row["STATUS"] == 1) # type: ignore
print(f"Total Number of Owned Items           : {mall_count}")

print("============================================================")

cursor_object.execute("SELECT * FROM beach_shack")
beach_data = cursor_object.fetchall()

print("Beach Shack Summary")
beach_cost = sum(row["COST"] for row in beach_data if row["STATUS"] == 1) # type: ignore
print(f"Total Cost of Owned Items             : {beach_cost}")
beach_boost = sum(row["BOOST"] for row in beach_data if row["STATUS"] == 1) # type: ignore
print(f"Total Boost of Owned Items            : {beach_boost}")
beach_count = sum(1 for row in beach_data if row["STATUS"] == 1) # type: ignore
print(f"Total Number of Owned Items           : {beach_count}")

print("============================================================")

cursor_object.execute("SELECT * FROM stadium_shack")
stadium_data = cursor_object.fetchall()

print("Stadium Shack Summary")
stadium_cost = sum(row["COST"] for row in stadium_data if row["STATUS"] == 1) # type: ignore
print(f"Total Cost of Owned Items             : {stadium_cost}")
stadium_boost = sum(row["BOOST"] for row in stadium_data if row["STATUS"] == 1) # type: ignore
print(f"Total Boost of Owned Items            : {stadium_boost}")
stadium_count = sum(1 for row in stadium_data if row["STATUS"] == 1) # type: ignore
print(f"Total Number of Owned Items           : {stadium_count}")

print("============================================================")

cursor_object.execute("SELECT * FROM amusement_park_shack")
amusement_park__data = cursor_object.fetchall()

print("Amusement Park Shack Summary")
amusement_park_cost = sum(row["COST"] for row in amusement_park__data if row["STATUS"] == 1) # type: ignore
print(f"Total Cost of Owned Items             : {amusement_park_cost}")
amusement_park_boost = sum(row["BOOST"] for row in amusement_park__data if row["STATUS"] == 1) # type: ignore
print(f"Total Boost of Owned Items            : {amusement_park_boost}")
amusement_park_count = sum(1 for row in amusement_park__data if row["STATUS"] == 1) # type: ignore
print(f"Total Number of Owned Items           : {amusement_park_count}")

print("============================================================")

cursor_object.execute("SELECT * FROM city_shack")
city_data = cursor_object.fetchall()

print("City Shack Summary")
city_cost = sum(row["COST"] for row in city_data if row["STATUS"] == 1) # type: ignore
print(f"Total Cost of Owned Items             : {city_cost}")
city_boost = sum(row["BOOST"] for row in city_data if row["STATUS"] == 1) # type: ignore
print(f"Total Boost of Owned Items            : {city_boost}")
city_count = sum(1 for row in city_data if row["STATUS"] == 1) # type: ignore
print(f"Total Number of Owned Items           : {city_count}")

print("============================================================")

cursor_object.execute("SELECT * FROM cantina_shack")
cantina_data = cursor_object.fetchall()

print("Cantina Shack Summary")
cantina_cost = sum(row["COST"] for row in cantina_data if row["STATUS"] == 1) # type: ignore
print(f"Total Cost of Owned Items             : {cantina_cost}")
cantina_boost = sum(row["BOOST"] for row in cantina_data if row["STATUS"] == 1) # type: ignore
print(f"Total Boost of Owned Items            : {cantina_boost}")
cantina_count = sum(1 for row in cantina_data if row["STATUS"] == 1) # type: ignore
print(f"Total Number of Owned Items           : {cantina_count}")

print("============================================================")
print("============================================================")

cursor_object.execute("SELECT * FROM levels")
levels_data = cursor_object.fetchall()

print("Levels Summary")
levels_cost = sum(row["COST"] for row in levels_data if row["STATUS"] == 1) # type: ignore
print(f"Total Cost of Owned Items             : {levels_cost}")
levels_boost = sum(row["BOOST"] for row in levels_data if row["STATUS"] == 1) # type: ignore
print(f"Total Boost of Owned Items            : {levels_boost}")
levels_count = sum(1 for row in levels_data if row["STATUS"] == 1) # type: ignore
print(f"Total Number of Owned Items           : {levels_count}")

print("============================================================")

cursor_object.execute("SELECT * FROM headquarters")
headquarters_data = cursor_object.fetchall()

print("Headquarters Summary")
headquarters_cost = sum(row["COST"] for row in headquarters_data if row["STATUS"] == 1) # type: ignore
print(f"Total Cost of Owned Items             : {headquarters_cost}")
headquarters_boost = sum(row["BOOST"] for row in headquarters_data if row["STATUS"] == 1) # type: ignore
print(f"Total Boost of Owned Items            : {headquarters_boost}")
headquarters_count = sum(1 for row in headquarters_data if row["STATUS"] == 1) # type: ignore
print(f"Total Number of Owned Items           : {headquarters_count}")

print("============================================================")

cursor_object.execute("SELECT * FROM kitchen")
kitchen_data = cursor_object.fetchall()

print("Kitchen Summary")
kitchen_cost = 5000000
print(f"Total Cost of Owned Items             : {kitchen_cost}")
kitchen_boost = sum(row["BOOST"] for row in kitchen_data if row["STATUS"] == 1) # type: ignore
print(f"Total Boost of Owned Items            : {kitchen_boost}")
kitchen_count = sum(1 for row in kitchen_data if row["STATUS"] == 1) # type: ignore
print(f"Total Number of Owned Items           : {kitchen_count}")

print("============================================================")
print("============================================================")

cursor_object.execute("SELECT * FROM franchise_levels")
franchise_levels_data = cursor_object.fetchall()

print("Franchise Levels Summary")
franchise_levels_cost = sum(row["COST"] for row in franchise_levels_data if row["STATUS"] == 1) # type: ignore
print(f"Total Cost of Owned Items             : {franchise_levels_cost}")
franchise_levels_boost = sum(row["BOOST"] for row in franchise_levels_data if row["STATUS"] == 1) # type: ignore
print(f"Total Boost of Owned Items            : {franchise_levels_boost}")
franchise_levels_count = sum(1 for row in franchise_levels_data if row["STATUS"] == 1) # type: ignore
print(f"Total Number of Owned Items           : {franchise_levels_count}")

print("============================================================")

cursor_object.execute("SELECT * FROM franchise_power")
franchise_power_data = cursor_object.fetchall()

print("Franchise Power Summary")
franchise_power_cost = sum(row["COST"] for row in franchise_power_data if row["STATUS"] == 1) # type: ignore
print(f"Total Cost of Owned Items             : {franchise_power_cost}")
franchise_power_boost = sum(row["BOOST"] for row in franchise_power_data if row["STATUS"] == 1) # type: ignore
print(f"Total Boost of Owned Items            : {franchise_power_boost}")
franchise_power_count = sum(1 for row in franchise_power_data if row["STATUS"] == 1) # type: ignore
print(f"Total Number of Owned Items           : {franchise_power_count}")

print("============================================================")

cursor_object.execute("SELECT * FROM franchise_upgrades")
franchise_upgrades_data = cursor_object.fetchall()

print("Franchise Upgrades Summary")
franchise_upgrades_cost = sum(row["COST"] for row in franchise_upgrades_data if row["STATUS"] == 1) # type: ignore
print(f"Total Cost of Owned Items             : {franchise_upgrades_cost}")
franchise_upgrades_boost = sum(row["BOOST"] for row in franchise_upgrades_data if row["STATUS"] == 1) # type: ignore
print(f"Total Boost of Owned Items            : {franchise_upgrades_boost}")
franchise_upgrades_count = sum(1 for row in franchise_upgrades_data if row["STATUS"] == 1) # type: ignore
print(f"Total Number of Owned Items           : {franchise_upgrades_count}")

print("============================================================")
print("============================================================")

print("Grand Total Summary")
total_cost = taco_cost + mall_cost + beach_cost + stadium_cost + amusement_park_cost + city_cost + cantina_cost + levels_cost + headquarters_cost + kitchen_cost
print(f"Grand Total Cost of Owned Items       : {total_cost}")
total_boost = taco_boost + mall_boost + beach_boost + stadium_boost + amusement_park_boost + city_boost + cantina_boost + ((levels_boost + headquarters_boost + kitchen_boost + franchise_levels_boost + franchise_power_boost + franchise_upgrades_boost + 2700) * 7)
print(f"Grand Total Boost of Owned Items      : {total_boost}")
total_count = taco_count + mall_count + beach_count + stadium_count + amusement_park_count + city_count + cantina_count + levels_count + headquarters_count + kitchen_count
print(f"Grand Total Number of Owned Items     : {total_count}")
total_franchise_cost = franchise_levels_cost + franchise_power_cost + franchise_upgrades_cost
print(f"Grand Total Cost of Franchise Items   : {total_franchise_cost}")
total_franchise_count = franchise_levels_count + franchise_power_count + franchise_upgrades_count
print(f"Grand Total Number of Franchise Items : {total_franchise_count}")

cursor_object.close()
conn.close()
