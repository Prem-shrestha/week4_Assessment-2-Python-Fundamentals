# Assessement 2 Python Fundamental
# 1.Create a list of dictionaries to store ride records

rides = [
    {"ride_id": 101, "driver": "Ram", "fare": 450, "status": "completed"},
    {"ride_id": 102, "driver": "Sita", "fare": 300, "status": "completed"},
    {"ride_id": 103, "driver": "Hari", "fare": 700, "status": "completed"},
    {"ride_id": 104, "driver": "Gita", "fare": 500, "status": "completed"},
]

# Display all ride records

print(rides)


# 2. Print all ride IDS

print("\n1. ALL RIDE IDs")

for ride in rides:
    print(ride["ride_id"])


# 3. Display only completed rides

print("\n2. Completed Rides")

for ride in rides:
    if ride["status"] == "completed":
        print(ride)

# 4. Calculate total fare for completed rides

print("\3. TOTAL FARE OF COMPLETED RIDES")

total_fare = 0
for ride in rides:
    if ride["status"] == "completed":
        total_fare += ride["fare"]

print("Total completed fare:", total_fare)

# 5. Count completed rides

print("\n4. COUNT COMPLETED RIDES")

completed_count = 0

for rides in rides:
    if ride["status"] == "completed":
        completed_count += 1

print("Number of completed rides:", completed_count)

# 6. Function to calculate average fare

print("\n5. AVERAGE FARE")

def calculate_average_fare(ride_list):
    total = 0
    count = 0

    for ride in ride_list:
        if ride["status"] == "completed":
            total += ride["fare"]
            count += 1

    if count == 0:
        return 0

    average = total / count
    return average

average_fare = calculate_average_fare(rides)

print("Average fare:", average_fare)

# 7. Display rides with fare grater than 400

print("\6. RIDES WITH FARE GRATER THAN 400")

for ride in rides:
    if ride["fare"] > 400:
        print(ride)