'''MY ROUTINE'''

name = input("What is your name? ")
print(f"Hello, {name}! Let's talk about your daily routine.")
print("YOUR ROUTINE")
print("Describe your daily routine in 6 steps.")

routine = {}

days = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"]

for day in days:
    print(f"\nLet's start with {day}:")
    daily_routine = []

    for i in range(6):
        step = input(f"Step {i+1}: ")
        daily_routine.append(step)

    routine[day] = daily_routine

print("\nYour routines are:")

for day, activities in routine.items():
    print(f"\n{day}:")
    for i, activity in enumerate(activities, 1):
        print(f"Step {i}: {activity}")
