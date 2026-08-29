


print("------WELLCOME TO TASKS MANAGMENT LIST------")


task_list=[]
no_of_tasks=int(input("Enter How Many Tasks you want to do : "))
for i in range(no_of_tasks):
     
    task=input("Enter  Task : ")
    task_list.append(task)
      
print("Todays Tasks : ",task_list)

print("Choose \n1 : Add\n2 : Update\n3 : Delete\n4 : View\n5 : Exit")
while(True):
    try : 
     a = int(input("Enter Your Choose : "))
    except ValueError :
        print("Please enter Intiger value only ")
        continue
    if(a==1):
        new_task=input("Enter Task : ")
        task_list.append(new_task)
        no_of_tasks+=1
        print("New task is Added successfully !..")
    elif(a==2):
        which_task_up=input("Enter which task do you want to update :  ") 
        by_which_task=input("Enter new task : ")   
        if(which_task_up not in task_list ):
            print("Task is not Present our in List")
            continue
        for i in range(no_of_tasks):
            if(which_task_up == task_list[i]):
                    task_list[i] = by_which_task
                    print("Task_updated successfully ! ")
                    break
    elif(a==3):
        which_task=input("Which Task you want to Delete : ")
        temp=True
        for i in range(no_of_tasks):
            if(which_task==task_list[i]):
                    del(task_list[i])
                    no_of_tasks-=1
                    print("Task is Deleted Successfully ! ..")   
                    temp=False            
                    break
        if(temp):        
            print("Task is not present ")
            
    elif(a==4):
        print("Todays All Tasks !..")
        for i in range(no_of_tasks) :
            print(i+1 , " : ",task_list[i])          
    elif(a==5):
        print("Thank You !\nFor using Task Managment List")
        break          
    else:
        print("Please Enter Valid choose ")          





   