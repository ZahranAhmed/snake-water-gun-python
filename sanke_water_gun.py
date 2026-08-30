import random

# snake=1
# water=0
# gun=-1

computer=random.choice([1,0,-1])
yourchoice=input("Enter your choice s , w , g :")
dictionary={"s":1,"w":0,"g":-1}
if yourchoice not in dictionary:
    print("Invalid choice! Please enter s, w, or g.")
else:
    younum = dictionary[yourchoice]
reversedictionary={1:"sanke",0:"water",-1:"gun"}

print(f"you choice is {reversedictionary[younum]} and computer chose {reversedictionary[computer]}")


#  the below line of code can also be written in few lines but it will decrese readablity
#  example:
#  if((computer-younum==-1 or (computer-younum==2))):  
#       Print("you loose") 
#   else:
#      print("you won")
#   but by doing this it will be difficult for others to understand it 

if(computer==younum):
    print("oooh it's draw")
else:
    if(computer==1 and younum==-1):  # 1-(-1)=-1
        print("you won")
    elif(computer==1 and younum==0):  # 1-0=1  => this subtraction is used in above logic
        print("you lost")
    elif(computer==-1 and younum==1):
        print("you lost")
    elif(computer==-1 and younum==0):
        print("you  won")
    elif(computer==0 and younum==1):
        print("you won")
    elif(computer==0 and younum==-1):
        print("you lost")
