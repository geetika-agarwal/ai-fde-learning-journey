from validators.DateValidator import is_valid_date, is_greater_date
from models.TravelPlan import TravelPlan
import json
from pathlib import Path
from datetime import datetime
from models.DayItinerary import DayItinerary
from models.DayActivity import DayActivity
from models.Expense import Expense

if __name__ == '__main__':

    def printTravelPlan(travelPlan):
        print("+===================+")
        print("Travel Plan ID: ", travelPlan['plan_id'])
        print("Trip Name: ", travelPlan['trip_name'])
        print("Destination: ", travelPlan['destination'])
        print("Start Date: ", travelPlan['start_date'].split(" ")[0])
        print("End Date: ", travelPlan['end_date'].split(" ")[0])
        print("Total Budget: ", travelPlan['currency'] + " " + str(travelPlan['total_budget']))
        print("Total Number of Days: ", travelPlan['total_number_of_days'])


    def mainScreen():
     # Start Main menu
        print("===============================================")
        print("             SMART TRAVEL PLANNER              ")
        print("===============================================")
        print()
        print("1. Create Travel Plan")
        print("2. View All Travel Plans")
        print("3. Search Travel Plan")
        print("4. Add Day Activities")
        # print("5. Show Day Activities")
        # print("6. Add Expenses")
        # print("7. Delete Expenses")
        # print("6. View Budget Summary")
        # print("7. View Travel Insights")
        # print("8. Update Travel Plan")
        # print("9. Delete Travel Plan")
        print("10. Exit")
        print()
        print("===============================================")
    
        try:
            choice = int(input("Enter your choice: "))
            if (choice < 0 or choice > 10):
                raise ValueError

            match choice:
                case 1: 
                    # Create a Travel Plan
                    print("Wow, Good choice! Let's get started by creating a Travel Plan")
                    tripName = input("Enter the Trip Name: ").strip()
                    while (tripName == ''):
                        tripName = input("Trip Name cannot be empty. Please enter a valid Trip Name: ").strip()
                    destination = input("Enter your Destination: ").strip()
                    while destination == '':
                        destination = input("Destination cannot be empty. Please enter a valid Destination: ").strip()
                    startDate = input("Enter Start Date (DD-MM-YYYY): ").strip()
                    while not is_valid_date(startDate):
                        startDate = input("The format of the date seems wrong. Enter the correct Start Date ('DD-MM-YYYY'): ").strip()
                    endDate = input("Enter End Date (DD-MM-YYYY): ").strip()
                    while not is_greater_date(end_date=endDate, start_date=startDate) or not is_valid_date(endDate):
                        if not is_greater_date(endDate, startDate):
                            endDate = input("End Date cannot be before Start Date. Enter the correct End Date ('DD-MM-YYYY'): ").strip()
                        elif not is_valid_date(endDate):
                            endDate = input("The format of the date seems wrong. Enter the correct End Date ('DD-MM-YYYY'): ").strip()
                    totalBudget = float(input("Enter Total Budget: "))
                    while totalBudget <= 0:
                        totalBudget = float(input("Budget cannot be less than zero. Enter the correct Total Budget: "))
                    currency = input("Enter currency. Skip if it's INR: ").strip()
                    if currency == '': currency = 'INR'

                    travelPlan = TravelPlan(tripName, destination, startDate, endDate, totalBudget, currency)
                    try: 
                        existingTravelPlans = list()
                        file_path = Path(__file__).resolve().parent / 'storage' / 'TravelPlans.json'
                        with open(file_path, mode="r") as file:
                            existingTravelPlans = json.load(file)

                        travelPlanJson = travelPlan.get_json()

                        existingTravelPlans.append(travelPlanJson)

                        with open(file_path, mode="w") as file:
                            json.dump(existingTravelPlans, file, indent=4)
                    except: 
                        print("Error in Uploading the Travel Plan, Try once again!")
                    else:
                        print("Travel Plan uploaded successfully!")
                    finally:
                        mainScreen()
        
                case 2: 
                    file_path = Path(__file__).resolve().parent / 'storage' / 'TravelPlans.json'
                    with open(file_path, mode="r") as file:
                        travelPlans = json.load(file)

                        for travelPlan in travelPlans:
                            printTravelPlan(travelPlan)

                        mainScreen()
                case 3: 
                    print()
                    tripName = input("Enter the Trip Name: ")

                    file_path = Path(__file__).resolve().parent / 'storage' / 'TravelPlans.json'
                    with open(file_path, mode="r") as file:
                        travelPlans = json.load(file)

                        filteredTravelPlans = list(filter(lambda plan: plan['trip_name'].lower() == tripName.lower(), travelPlans))

                        if len(filteredTravelPlans) == 0:
                            print("There is no trip with this Trip Name")

                        else: 
                            for travelPlan in filteredTravelPlans:
                                printTravelPlan(travelPlan)

                        mainScreen()
                case 4:
                    travel_plans_file_path = Path(__file__).resolve().parent / 'storage' / 'TravelPlans.json'

                    with open(travel_plans_file_path, mode="r") as travelPlansFile:
                        existingTravelPlans = json.load(travelPlansFile)
                        if len(existingTravelPlans) == 0:
                            print("There are no Travel Plans. Try adding one first")
                            mainScreen()

                        tripName = input("Enter the Trip name for which you want to add a Day Itninerary: ").strip()

                        filteredTravelPlans = list(filter(lambda plan: plan['trip_name'].lower() == tripName.lower(), existingTravelPlans))

                        while len(filteredTravelPlans) == 0:
                            print("There is no trip with this Trip Name")
                            print("Here are the Trip Names available: ")
                            for travelPlan in existingTravelPlans:
                                print(travelPlan['trip_name'], end=", ")
                            
                            tripName = input("Enter Trip Name: ").strip()
                            filteredTravelPlans = list(filter(lambda plan: plan['trip_name'].lower() == tripName.lower(), existingTravelPlans))

                        while len(filteredTravelPlans) > 1:
                            print("There are multiple Trips with this Trip Name")
                            print("Here are the Plan IDs available: ")
                            for travelPlan in filteredTravelPlans:
                                print(travelPlan['plan_id'][:6])

                            planId = input("Enter the Plan ID: ")
                            filteredTravelPlans = list(filter(lambda plan: plan["plan_id"][:6] == planId, existingTravelPlans))
                            

                        if len(filteredTravelPlans) == 0:
                            print("Invalid Travel Plan selection. Go Back to Main Screen!")
                            mainScreen()
                        else:
                            selectedTravelPlan = filteredTravelPlans[0]

                            planId = selectedTravelPlan['plan_id']
                            totalNumberOfDays = selectedTravelPlan['total_number_of_days']
                            startDateStr = selectedTravelPlan['start_date'].split(" ")[0]
                            endDateStr = selectedTravelPlan['end_date'].split(" ")[0]
                            totalBudget = selectedTravelPlan['total_budget']

                            dayNumber = int(input("Enter Day Number: "))

                            while dayNumber > totalNumberOfDays:
                                print(f"You cannot plan a day outside of the Trip. There are only {totalNumberOfDays} available.")
                                dayNumber = int(input("Enter a valid Day Number: "))

                            date = input("Enter the date of the activity. The start date is: " + startDateStr + " and the end date is: " + endDateStr+": ").strip()

                            while not is_valid_date(date):
                                date = input("Enter the valid date format ('DD-MM-YYYY') of the activity. The start date is: " + startDateStr + " and the end date is: " + endDateStr).strip()

                            location = input("Enter Activity Location: ").strip()

                            activityName = input("Enter Activity Name: ").strip()
                            description = input("Enter Activity Description: ").strip()
                            estimatedBudget = float(input("Enter Activity Budget: "))
                            allowExceedBudget = False

                            while estimatedBudget > totalBudget and not allowExceedBudget:
                                print("The Budget is exceeding. Do you want to exceed the budget?")
                                print("1. Yes")
                                print("2.. No")

                                budget_choice = int(input("Select Yes or No choice: "))
                                if (budget_choice == 1): 
                                    allowExceedBudget = True
                                
                                estimatedBudget = float(input("Budget for the activity: "))

                            totalBudget = totalBudget - estimatedBudget

                            dayItinerary = DayItinerary(planId, dayNumber, date, location, activityName, description, estimatedBudget)

                            expense = Expense(planId, 'Activity', description, estimatedBudget, date)

                            expenseFilePath = Path(__file__).resolve().parent / 'storage' / f'Expense_{planId}.json'

                            existingExpenses = list()

                            if expenseFilePath.exists():
                                with open(expenseFilePath, mode="r") as file:
                                    existingExpenses = json.load(file)

                            existingExpenses.append(expense.get_json())

                            with open(expenseFilePath, mode="w") as file:
                                json.dump(existingExpenses, file, indent=4)

                            activity_choice = int(input("Do you want to add more activities for this location?:\n 1. Yes \n 2. No \n"))

                            while activity_choice == 1:
                                activityName = input("Enter Activity Name: ").strip()
                                description = input("Enter Activity Description: ").strip()
                                estimatedBudget = float(input("Enter Activity Budget: "))
                                allowExceedBudget = False
    
                                while estimatedBudget > totalBudget and not allowExceedBudget:
                                    print("The Budget is exceeding. Do you want to exceed the budget?")
                                    print("1. Yes")
                                    print("2.. No")
    
                                    budget_choice = int(input("Select Yes or No choice: "))
                                    if (budget_choice == 1): 
                                        allowExceedBudget = True
                                    
                                    estimatedBudget = float(input("Budget for the activity: "))

                                totalBudget = totalBudget - estimatedBudget

                                dayItinerary.addActivity(activityName, description, estimatedBudget)

                                with open(expenseFilePath, mode="r") as file:
                                    existingExpenses = json.load(file) or []

                                existingExpenses.append(expense.get_json())
    
                                with open(expenseFilePath, mode="w") as file:
                                    json.dump(existingExpenses, file, indent=4)

                                activity_choice = int(input("Do you want to add more activities for this location?:\n 1. Yes \n 2. No \n"))  

                            activitiesFilePath = Path(__file__).resolve().parent / 'storage' / f'DayItinerary_{planId}.json'  

                            existingActivities = list()
                            if (activitiesFilePath.exists()):
                                with open(activitiesFilePath, 'r') as file:
                                    existingActivities = json.load(file) or []

                            existingActivities.append(dayItinerary.getActivitiesJson())

                            with open(activitiesFilePath, 'w') as file:
                                json.dump(existingActivities, file, indent=4)

                    mainScreen()
                # case 5: pass
                # case 6: pass
                # case 7: pass
                # case 8: pass
                # case 9: pass
        except ValueError:
            print("Enter a valid choice")

    mainScreen()
    
    