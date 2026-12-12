Expenses = []
print("------Welcome to your personal Expense Tracker!-------")
while True:
    print("Please select the option(1-5)!!")
    print("1. Add your expenses.")
    print("2. View your expenses.")
    print("3. Calculate your overall expenses.")
    print("4. Delete your expenses.")
    print("5. Exit")

    user_input = (input("Enter a number (1-5): "))
    if user_input == "1":
        expense_name = input("Enter your expense name: ")
        amount = float(input("Enter your expense amount: "))
        category = input("Enter the category of your expense: ")    
        expense = {
           "Name": expense_name,
           "Amount": amount,
           "Category": category
        }           
        Expenses.append(expense)
        print("Your expense added successfully.")
    elif user_input == "2":
      print("Your expenses are listed below!!")
      for i, expense in enumerate(Expenses):
         print(f"{i+1}. {expense['Name']}")
         print(f"     Amount: Rs. {expense['Amount']} ")
         print(f"     Category: Rs. {expense['Category']}")
    elif user_input == "3":
       total = 0
       for expense in Expenses:
          total += expense["Amount"]
       print(f"Your total expenses is {total}")        
    elif user_input == "4":
       if len(Expenses) == 0:
          print("You haven't enter any expenses yet!!")
       else:
            for i, expense in enumerate(Expenses):
                print(f"{i+1}. {expense['Name']}")     
                print(f"     Amount: Rs. {expense['Amount']} ")
                print(f"     Category: Rs. {expense['Category']}") 

            askToRemove = int(input("What expense you want to remove: "))
            if(1 <= askToRemove <= len(Expenses)):
                removed = Expenses.pop(askToRemove - 1)
                print(removed, "is removed from the expenses.")
            else:
                print("Invalid input!!") 
    elif user_input == "5":
       print("Thank you Love yaa!!")
       break
    else:
       print("Invalid option. Please select the valid option (1-5)!!") 
         
    
       
         