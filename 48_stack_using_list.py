# Program 48: Stack Using List
stack = []
while True:
    choice = input("1.Push 2.Pop 3.Show 4.Exit: ")
    if choice == "1":
        stack.append(input("Value: "))
    elif choice == "2":
        print("Popped:", stack.pop() if stack else "stack is empty")
    elif choice == "3":
        print(stack)
    elif choice == "4":
        break
