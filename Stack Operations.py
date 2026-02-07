#Assignment 3:
stack = []
MAX_SIZE = int(input("Enter the Size of the Stack: "))

def push():
    element = input("Enter element to push: ")
    if len(stack) < MAX_SIZE:
        stack.append(element)
        print(f"Element pushed onto stack: {element}")
    else:
        print("Stack is full.")

def pop():
    if not stack:
        print("stack is empty.")
    else:
        index = int(input("Enter the element index to pop: "))
        removed = stack.pop(index)
        print(f"Popped element: {removed}")  

def peek():
    if not stack:
        print("Stack is empty.")
    else:
        print(f"Top Element: {stack[-1]}")       

def display():
    if not stack:
        print("Stack is empty.")
    else:
        print("Stack elements (top to bottom)")
        for item in reversed(stack):
            print(item)
            
def is_underflow():
    if len(stack)==0:
        print("stack underflow.")
    else:
        print("Stack is not underflow.")

def is_overflow():
    if len(stack) >= MAX_SIZE:
        print("Stack Overflow.")
    else:
        print("Stack is not full.")
        
while True:
    print("\n--Stack menu--")
    print("1. Push")
    print("2. Pop")
    print("3. Peek")
    print("4. Display")
    print("5. Stack underflow")
    print("6. Stack overflow")
    print("7. Exit")

    choice = input("Enter Your choice (1-7): ")

    if choice == '1':
        push()
    elif choice == '2':
        pop()
    elif choice == '3':
        peek()
    elif choice == '4':
        display()
    elif choice == '5':
        is_underflow()
    elif choice == '6':
        is_overflow()
    elif choice == '7':
        print("Exiting Stack Program.")
        break
    else:
        print("Invalid choice! Try again.")
