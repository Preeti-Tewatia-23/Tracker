'''
import pandas as pd
data = {
    'Name': ['Preeti', 'Ravi', 'Sita'],
    'Age': [90,85,92],
    'Subject': ['Math', 'Science', 'English']
}

df = pd.DataFrame(data)
print(df)

df['Result'] =  ['Pass', 'Pass', 'Fail', 'Pass']
print(df) 

file = open("Output.txt", "w")
print("Redirected output", file = file)
file.close()          '''

import math
radius = float(input("Enter the radius of the sphere: "))
volume = (4/3) * math.pi * radius ** 3
print("The volume of the sphere is: ", volume)