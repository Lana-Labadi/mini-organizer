class Task:
    def __init__(self,title):
        self.title=title
        self.done=False
    def mark_done(self):
        self.done=True
        
    def __str__(self):
        return f"{self.title}-{self.done}"
class Expense:
    def __init__(self,title,amount,category):
        self.title=title
        self.amount=amount
        self.category=category
    def __str__(self):
        return f"{self.category}|{self.title}:{self.amount}$"
    

class Organizer:
    def __init__(self):
        self.tasks=[]
        self.expenses=[]

    def add_task(self,task):
        self.tasks.append(task)
    def add_expense(self,expense):
        self.expenses.append(expense)
    def show_tasks(self):
        for task in self.tasks:
            print(task)
    def show_expenses(self):
        for expense in self.expenses:
            print(expense)
    def total_expenses(self):
        result=sum(expense.amount for expense in self.expenses)
        return(f"total expenses : {result}$") 
    def save(self):
        with open("organizer.txt","w")as file:
            for task in self.tasks:
                
                file.write(f"TASK|{task.title}|{task.done}\n")
                
            for expense in self.expenses:
                
                file.write(f"EXPENSE|{expense.title}|{expense.amount}|{expense.category}\n")

    def load(self):
        self.tasks=[]
        self.expenses=[]
        try:
            with open("organizer.txt","r")as file:
                for line in file:
                    parts=line.strip().split("|")
                    if parts[0]=="TASK":
                        _,title,done=line.strip().split("|")
                        
                        task=Task(title)
                        if done=="False":
                            task.done=False
                        else:
                            task.done=True
                        self.tasks.append(task)
                    elif parts[0]=="EXPENSE":
                        _,title,amount,category=line.strip().split("|")
                        expense=Expense(title,float(amount),category)
                        self.expenses.append(expense)

                
        except FileNotFoundError:
            pass