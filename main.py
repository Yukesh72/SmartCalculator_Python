import math as m

def calculator():
    print("----------------------------")
    print("Smart Calculator!")
    print("----------------------------")
    print(" 1.Addition","\n","2.Subraction","\n","3.Multiply","\n","4.Division","\n","5.Power","\n","6.Square Root")

    print("----------------------------")
    choice=int(input("Enter Your choice :"))
    
    if choice in [1,2,3,4]:
        a=float(input("Enter First Number :"))
        b=float(input("Enter second number :"))
    elif choice==5:
        a1=float(input("Enter a number :"))
        a2=float(input("Enter its Power :"))
    elif choice==6:
        s=float(input("Enter a number for Square root :"))

    print("----------------------------")
    print("Result :")


    try:
        if choice==1:
            print("Addition : ",a+b)
            with open("history.txt","a") as f:
                f.write(f"Addition :{a} + {b} = {a+b}\n")

        elif choice==2:
            print("Subraction : ",a-b)
            with open("history.txt","a") as f:
                f.write(f"Subraction :{a} - {b} = {a-b}\n")

        elif choice==3:
            print("Multiply : ",a*b)
            with open("history.txt","a") as f:
                f.write(f"Multiply :{a} * {b} = {a*b}\n")

        elif choice==4:
            if b==0:
                print("cant divide by zero!")
            else:
                print("Division : ",a/b)
                with open("history.txt","a") as f:
                    f.write(f"Divide :{a} / {b} = {a/b}\n")

        elif choice==5:
            print("Power of :",a1**a2)
            with open("history.txt","a") as f:
                f.write(f"Power of :{a1} ** {a2} = {a1**a2}\n")

        elif choice==6:
            print("Square root of ",s,"=",m.sqrt(s))
            with open("history.txt","a") as f:
                f.write(f"Square root of {s} = {m.sqrt(s)}\n")

        else:
            print("Invalid Choice !")

    except ValueError:
        print("unexpected error")

    finally:
        print("--------------------------")

calculator()
