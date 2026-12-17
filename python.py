print("SMART MACHINE TO DETECT HEALTH PROBLEMS")

print("\nChoose Symptoms:")
print("1. Fever")
print("2. Cough")
print("3. Headache")
print("4. Stomach Pain")

choice = int(input("Enter your symptom choice: "))

if choice == 1:
    print("\nPossible Problem: Viral Fever")
    print("Suggestion: Drink water and take rest")

elif choice == 2:
    print("\nPossible Problem: Cold and Cough")
    print("Suggestion: Take steam and warm fluids")

elif choice == 3:
    print("\nPossible Problem: Migraine or Stress")
    print("Suggestion: Take proper sleep")

elif choice == 4:
    print("\nPossible Problem: Digestion Problem")
    print("Suggestion: Eat healthy food")

else:
    print("\nInvalid Input")