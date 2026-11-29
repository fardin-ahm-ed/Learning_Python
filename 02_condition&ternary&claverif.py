# Claver if

# age = int(input("age:"))
# # <var> = (false_value,true_vlue)[condition]
# vote = ("yes","no")[age<18]
# print(vote)

# sal = float(input("Salary:"))
# tax = sal*(0.1,0.2)[sal>50000]
# print(tax)
device = input("Enter device name:")

match device:
    case "mouse"| "keyboard" | "trackpad" :
        print("Input device")
    case "monitor":
        print("output device")
    case _:
        print("Unknown device")
