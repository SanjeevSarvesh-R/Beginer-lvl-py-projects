Operator=input("Enter the operator: ")
number_1=float(input("Enter 1st number:"))
number_2=float(input("Enter 2nd number:"))

if Operator=="+":
    result = number_1+number_2
elif Operator =="-":
    result=number_1-number_2
elif Operator =="*":
    result=number_1*number_2
elif Operator=="/":
    if number_2!=0:
         result=number_1/number_2
    else:
        result= "infinite"
print(result)