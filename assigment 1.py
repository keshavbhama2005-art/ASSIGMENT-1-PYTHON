def calculate_bmr(weight, height, age, sex):
    if sex == "male":
        return 88.362 + (13.397 * weight) + (4.799 * height) - (5.677 * age)
    else:
        return 447.593 + (9.247 * weight) + (3.098 * height) - (4.330 * age)

def daily_calories(bmr, activity_level):
    factors = {"Not active": 1.2, "lightly active": 1.375, 
               "moderately active": 1.55, "very active": 1.725}
    return bmr * factors.get(activity_level, 1.2)

sex = input("Enter sex (male/female): ")
age = int(input("Enter age: "))
weight = float(input("Enter weight: "))
height = float(input("Enter height: "))
activity = input("Enter activity level (Not active, lightly active, moderately active, very active): ")

bmr = calculate_bmr(weight, height, age, sex)
calories_needed = daily_calories(bmr, activity)
print("Your daily calorie need:", round(calories_needed))

week = [ ]
for i in range(7):
    intake = int(input(f"Day {i+1} calorie intake: "))
    week.append(intake)
print("Total:", sum(week), "Average:", sum(week)/7, "Max:", max(week), "Min:", min(week))
