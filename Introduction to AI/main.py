print("Hello, I am an AI chatbot. What's your name?")
name=input()

print(f"Nice to meet you {name}. \n How may I assist you today?\n1.Apply for leave.\n2.Book appointment with nurse\n3.Exit")

choice=input()
if choice=='1' :
    grade=input("Enter your grade")
    reason=input("Enter your reason:\n")
    print(f"Name: {name}\nGrade: {grade}\nReason for leave\n{reason}")
    print("Leave Successfully approved")
elif choice=='2' :
    grade=input("Enter your grade")
    reason=input("Enter your reason:\n")
    print(f"Name: {name}\nGrade: {grade}\nReason for leave\n{reason}")
    print("Appointment done")
elif choice=='3' :
    print("Thank you for using our chatbot assistant")
    exit