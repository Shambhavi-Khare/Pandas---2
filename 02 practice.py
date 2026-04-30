import pandas as pd
 
Data={'Name':('Shubhi','Avantika','Arunita'),
      'Age':(19,20,25),
      'Salary':(50000,25000,30000)}


df=pd.DataFrame(Data)
print(df)

high_salary=df[df['Salary']>25000]
print(high_salary)

filtered=df[(df['Age']>20)&(df['Salary']>25000)]
print(filtered)

filtered_or=df[(df['Age']>20)|(df['Salary']>25000)]
print(filtered_or)