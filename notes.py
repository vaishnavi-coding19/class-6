
day = input("Enter the day:")
# Smart School Day Planner - Topic 1
if day in ("Saturday", "Sunday"):
    print("Day type : Weekend - enjoy your free time!")
elif day == "Monday":
    print("Day type : First day of the week.")
elif day == "Friday":
    print("Day type : Last school day.")
elif day in ("Tuesday", "Wednesday", "Thursday"):
    print("Day type : Regular school day.")
else:
    print("Day type : Day not recognised.")

#Comment-AND Operator.
# Topic 2 - AND operator
weather = input("Enter the weather:")
homework = input("Have you finished Homework?")
if weather == "sunny" or homework == "yes":
    print("After school: Head to the park!")

#NOT Opearator
is_raining = False
print(not is_raining)  