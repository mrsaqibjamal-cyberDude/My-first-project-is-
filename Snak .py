# Calculator Program by a Beginner
print("=" * 30)
print("     PHONE SE BANAYA CALCULATOR     ")
print("=" * 30)

def calculator():
    print("\nOptions:")
    print("1. Addition (+)")
    print("2. Subtraction (-)")
    print("3. Multiplication (×)")
    print("4. Division (÷)")
    
    choice = input("\nOperation choose karo (1/2/3/4): ")
    
    num1 = float(input("Pehla number dalo: "))
    num2 = float(input("Dusra number dalo: "))
    
    if choice == '1':
        result = num1 + num2
        print(f"\n✅ Result: {num1} + {num2} = {result}")
    elif choice == '2':
        result = num1 - num2
        print(f"\n✅ Result: {num1} - {num2} = {result}")
    elif choice == '3':
        result = num1 * num2
        print(f"\n✅ Result: {num1} × {num2} = {result}")
    elif choice == '4':
        if num2 != 0:
            result = num1 / num2
            print(f"\n✅ Result: {num1} ÷ {num2} = {result}")
        else:
            print("\n❌ Error: Zero se divide nahi kar sakte!")
    else:
        print("\n❌ Galat choice! 1-4 ke beech me select karo")

# Program run karo
calculator()

print("\n" + "=" * 30)
print("Program khatam! Seekhte raho 💪")
print("=" * 30)