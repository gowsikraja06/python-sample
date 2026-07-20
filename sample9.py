salary=int(input("SALARY SOLLU DA:"))
age=int(input("AGE SOLLU DA:"))
if(salary>=20000 or age<=25):
    loan=int(input("LOAN:"))
    if(loan>=50000):
        print("ur eligilble")
    else:
        print("poitu vada thambi")
else:
    print("ur not eligible for loan")    