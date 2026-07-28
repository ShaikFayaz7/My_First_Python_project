# expenses tracker mini project

expenses = [] #all expenses is created in form of list.

print("welcome to the expense tracker.\n and make an expenses in wise do not spend on unwanted things \n money is important")

while True:
    print("=======menu=======");
    print("1.add expenses");
    print("2.view all expenses")
    print("3.view of total of spending")
    print("4.exit");
    
    choice = int(input("enter your choice to get an expenses tracker:"))


    if(choice == 1):
        date = input("enter the date of expenses to add:")
        categeory = input("enter the expenses what type is it:")
        description = input("what a perticular thing is bought on this date :")
        amount = float(input("enter the value of amount of this day with details of each product:"))

        expense ={
            "date": date,
            "categeory": categeory,
            "description": description,
            "amount": amount
        }
        expenses.append(expense)
        print("your expenses is added succesfully. and you can add more if you want.");

    elif(choice == 2):
        if(len(expenses) == 0):
            print("first add the expenses the check expenses is empty:")
        else:
             print("this are all your expenses")
             count =1
             for eachitem in expenses:
                 print(f"the item {count} -> {eachitem["date"]}, and {eachitem["categeory"]}, and {eachitem["description"]}, and last {eachitem["amount"]}")
                 count = count+1
    
    elif(choice == 3):
          total = 0
          for eachitem in expenses:
            total = total + eachitem["amount"];
          print("your spending in total amount is:", total);
    
    elif(choice == 4):
         print("the program is exit successfully");
         break;
    else:
        print("invalid choice")

print("thank you for using for our expenses tracker for your need \n thank you give five star writing for our maintences");
