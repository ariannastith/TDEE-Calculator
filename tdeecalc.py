bmr = 0
tdee = 0

gender = input("Are you male or female?")
age = int(input("How old are you?"))
height_in_feet = int(input ("How tall are you in feet?"))
height_in_inches= int(input("How tall are you in inches?"))
weight = int(input("How much do you weigh in pounds?"))

cm=(height_in_feet * 30.48) + (height_in_inches * 2.54)
kg = weight * 0.453592

if gender == "male":
    bmr = (10 * kg) + (6.25 * cm) - (5*age) + 5
elif gender == "female":
    bmr = (10*kg) + (6.25*cm) - (5*age) - 161

print(bmr)

activity_level = {1: "If you are sedentary (little or no exercise) ",
                  2:"If you are lightly active (little exercise or sports 1-3 days/week)",
                  3:"If you are moderately active (moderative exercise 3-5 days/week)",
                  4:"If you are very active (hard exercise 6-7 days/week",
                  5: "If you are super active (very hard exercise and a physical job)"
                  }

for i in activity_level: 
    print(i, ":", activity_level[i])
print()
choice = int(input("Enter the number of the activity level you identify with most:"))

while not 1 <= choice <= 5:
    for i in activity_level: 
        print(i, ":", activity_level[i])
    print()
    choice = int(input("Enter the number of the activity level you identify with most:"))


if choice==1:
    tdee=bmr*1.2
elif choice == 2:
    tdee=bmr*1.375
elif choice == 3:
    tdee=bmr*1.55
elif choice == 4:
    tdee=bmr*1.725
elif choice == 5:
    tdee=bmr*1.9

print(tdee)

#print(activity_level)