principle=0
rate=0
time=0

while principle <=0:
    principle = float(input("enter principle:"))
    if principle<=0:
        print("Intrest rate cant be less than or equal to zero")

while rate <=0:
    rate = float(input("enter rate :"))
    if rate<=0:
        print("Rate cant be equal to zero or less")

while time <=0:
    time= float(input("enter time:"))
    if time <=0:
        print("time cant be equal to zero or less than zero")
total = principle* pow((1+rate/100),time)
print(f"your total is{total}")