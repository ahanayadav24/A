# a5 Vacuum Cleaner Agent
import random
rooms = {"A": random.choice(["Clean", "Dirty"]),
         "B": random.choice(["Clean", "Dirty"])}
location = random.choice(["A", "B"])
print("Start:", rooms, "| Vacuum in room", location)
while "Dirty" in rooms.values():
    if rooms[location] == "Dirty":
        print("Room", location, "is Dirty -> SUCK")
        rooms[location] = "Clean"
    else:
        location = "B" if location == "A" else "A"
        print("Room is Clean -> move to room", location)
print("Both rooms clean:", rooms)
