# Name = Shivangi       Date = 06-10-25
# Title = Daily Calorie Tracker

# This program helps the user to track how many calories they eat in a day
# It also saves the record into a text file so user can check later

import datetime   # importing datetime to show current date and time when log is saved

print("Welcome to Daily Calorie Tracker\n")

# asking user how many meals they had today
num = int(input("How many meals did you have today? "))

# making empty lists to keep meal names and their calories
meal_name = []
meal_cal = []

# using for loop to take names and calories from user
for i in range(num):
    name = input("Enter meal name: ")   
    cal = float(input("Enter calories for " + name + ": "))  
    meal_name.append(name)    
    meal_cal.append(cal)      

# now calculating total and average
total_cal = sum(meal_cal)
avg_cal = total_cal / num

# asking user how many calories they are allowed in a day
limit = float(input("\nEnter your daily calorie limit: "))

#meal table
print("\nMeal Summary:\n")
print("Meal\tCalories")
for i in range(num):
    print(meal_name[i], "\t", meal_cal[i])
print("Total\t", total_cal)
print("Average\t", avg_cal)

# checking if user crossed the calorie limit or not
if total_cal > limit:
    print("\nYou ate more than your daily limit ")
else:
    print("\nYou are within your daily limit ")

# asking user if they want to save data in file
save = input("\nDo you want to save your log? (yes/no): ")

if save.lower() == "yes":
    # getting current date and time so we can store when this data was recorded
    now = datetime.datetime.now()
    dt = now.strftime("%d-%m-%Y  |  %I:%M %p")

    # making or opening file where data will be stored
    file = open("calorie_log.txt", "a")

    # writing data into file in a table like form
    file.write("\n------ DAILY CALORIE LOG ------\n")
    file.write("Log Date: " + dt + "\n")
    file.write("-------------------------------\n")
    file.write("Meal\tCalories\n")
    for i in range(num):
        file.write(meal_name[i] + "\t" + str(meal_cal[i]) + "\n")
    file.write("-------------------------------\n")
    file.write("Total\t" + str(total_cal) + "\n")
    file.write("Average\t" + str(avg_cal) + "\n")
    file.write("Limit\t" + str(limit) + "\n")
    if total_cal > limit:
        file.write("Status\tLimit Exceeded\n")
    else:
        file.write("Status\tWithin Limit\n")
    file.write("-------------------------------\n")
    file.close()

    # confirming user that log is saved
    print("\nYour log has been saved successfully in calorie_log.txt file.")
else:
    print("\nYou chose not to save the log. Data will not be saved.")

print("\nThank you for using the Daily Calorie Tracker!")
