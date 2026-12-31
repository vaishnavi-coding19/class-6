# Step 1: Print the welcome message: "=== Smart School Day Planner ===".
print("=== Smart School Day Planner ===")
# Step 2: Use input() to ask for the day, weather, and homework status. Store each in a variable.
day = input("Enter the day:")
weather = input("Enter the weather:")
homework = input("Enter the homework status:")

# Step 3: Print the plan header using the day variable in an f-string.
print(f"Plan for {day}:")


# Step 4: Write if-elif-else to classify the day type s(weekend / Monday / Friday / other school day).
if day in ("saturday", "sunday"):
   print("Day type: Weekend - enjoy your free time")
elif day == "monday":
   print("Day type: First day of the week.")
elif day == "friday":
   print("Day type: Last School Day.")

 
# Step 5: Write an if statement using AND to check sunny weather and homework done together.
if weather == "sunny" and homework == "yes":
      print("After school: Head to the park!")


# Step 6: Write an if statement using OR to check rainy or cloudy weather.
if weather == "rainy" or weather == "cloudy":
      print("After school: Stay inside and play indoor games.")


# Step 7: Write an if statement using NOT to catch when homework is not done.
if not (homework == "yes"):
      print("After school: Finish your homework first before playing.")
# Step 8: Write if-elif-else using AND, OR, and NOT combined to print the best plan message.
if weather == "rainy" and not (homework =="yes"):
      print("Best plan: Stay in,do your homework first.")

# Step 9: Print the closing message: "Plan complete! Have a wonderful day!"
print("Plan complete! Have a wonderful day!")

# Step 10: Run the program with three different combinations of inputs to test all branches.