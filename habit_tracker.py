import json
import datetime

def load_data():
    try:
        with open("habits_data.json", "r") as file:
            return json.load(file)
    except FileNotFoundError:
        return {}

def save_data(data):
    with open("habits_data.json", "w") as file:
        json.dump(data, file, indent=4)

def weekly_summary(data):
    print("\nThis week's progress:")
    print("----------------------")
    
    today = datetime.date.today()
    last_7_days = []
    
    for i in range(7):
        day = str(today - datetime.timedelta(days=i))
        last_7_days.append(day)
    
    for habit in habits:
        count = 0
        total = 0
        for day in last_7_days:
            if day in data:
                total += 1
                if data[day].get(habit, False):
                    count += 1
        
        if total > 0:
            if count == total:
                emoji = "✅"
            elif count == 0:
                emoji = "❌"
            else:
                emoji = "📈"
            print(f"{habit:<20} {count}/{total} {emoji}")

habits = [
    "Study",
    "Gym",
    "Vitamins",
    "Journaling",
    "Record",
    "Post"
]

today = str(datetime.date.today())
data = load_data()

print("Today's Habits")
print("--------------")

completed = {}

for habit in habits:
    answer = input(f"Did you complete '{habit}' today? (y/n): ")
    if answer == "y":
        completed[habit] = True
    else:
        completed[habit] = False

data[today] = completed
save_data(data)

print("\nToday's summary:")
for habit, done in completed.items():
    if done:
        print(f"[✅] {habit}")
    else:
        print(f"[❌] {habit}")

print("\nData saved! ✅")

weekly_summary(data)