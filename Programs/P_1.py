'''
file = open("P_1.txt", "r")  # read file
content = file.read() # read entire data
print(content)
file.close() # best practice



file = open("P_1.txt","r")
content = file.readline()   # read first line
print(content)
file.close() 



file = open("P_1.txt","r")
content = file.readlines() # list entire data
print(content)
file.close()



# write to a file :- 
file = open("P_1.txt","w")  # write mode
file.write("Namaste, kse ho !")
file.close()

file = open("P_1.txt","a")  # append mode
file.write("\nRam Ram Ji !")
file.close()



# close a file ( using with statement)
with open("P_1.txt","r") as file:
    content = file.readline()
    print(content)
    


file = open('P_1.txt',"r")
line_number = 1
for line in file:
    print(f"line{line_number}:{line.strip()}")
    line_number += 1
file.close()



# To delete a file
import os
if os.path.exists("P_1.txt"):
    os.remove("P_1.txt")
else:
    print("The file does not exits")    



from functools import partial

def send_email(to, subject, body, urgent = False):
    print(f"To: {to}")
    print(f"Subject: {subject}")
    print(f"Urgent: {urgent}")
    print(body)

send_urgent_email = partial(send_email, urgent = True)

send_urgent_email(
    to = "team@company.com",
    subject = "Server down",
    body = "Please check the production server immediately."
)
'''
for i in range(6):
    if i == 3:
        pass
    print(i)


