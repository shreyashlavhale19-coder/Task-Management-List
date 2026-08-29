
def add():
    new_task=input("Enter Task : ")
    task_list.append(new_task)
    print("New task is Added successfully !..")

def Update():
        which_task_up=input("Enter which task do you want to update :  ") 
        by_which_task=input("Enter new task : ")   
        if(which_task_up not in task_list ):
            print("Task is not Present our in List")
            return 
        for i in range(len(task_list)):
            if(which_task_up == task_list[i]):
                    task_list[i] = by_which_task
                    print("Task_updated successfully ! ")
                    break
def Delete():
        which_task=input("Which Task you want to Delete : ")
        temp=True
        for i in range(len(task_list)):
            if(which_task==task_list[i]):
                    del(task_list[i])
                    print("Task is Deleted Successfully ! ..")   
                    temp=False            
                    break
        if(temp):        
            print("Task is not present ")
def view():
          if(len(task_list)==0):
               print("No tasks available!")
               return
          else:
            print("Todays All Tasks !..")
            for i in range(len(task_list)) :
                print(i+1 , " : ",task_list[i])       


print("------WELCOME TO TASKS MANAGEMENT LIST------")


task_list=[]
while True :
     try : 
      no_of_tasks=int(input("Enter How Many Tasks you want to do : "))
      break
     except ValueError :
          print("Please enter valid integer")
     
for i in range(no_of_tasks):
     
    task=input("Enter  Task : ")
    task_list.append(task)

print("Todays Tasks : ",task_list)

print("Choise \n1 : Add\n2 : Update\n3 : Delete\n4 : View\n5 : Exit")
while(True):
    try : 
     a = int(input("Enter Your Choice : "))
    except ValueError :
        print("Please enter a valid choice  ")
        continue
    if(a==1):
        add()
    elif(a==2):
         Update()
    elif(a==3):    
       Delete()
    elif(a==4):
         view()
    elif(a==5):
        print("Thank You !\nFor using Task Managment List")
        break          
    else:
        print("Please Enter Valid choice ")          





   