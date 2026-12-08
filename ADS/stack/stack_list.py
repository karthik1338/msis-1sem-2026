class stack:
    def __init__(self):
        self.items = []

    def isEmpty(self):
        return len(self.items) == 0

    def push(self,data):
        self.items.append(data)

    def pop(self):
        if self.isEmpty():
            print("Stack is Empty")
            return 
        print(f"Element {self.items.pop()} is poped")
         

    def peek(self):
        return self.items[-1] if self.isEmpty else None

    def display(self):
        if self.isEmpty() :
            print("Stack is Empty")
            return
        for i in self.items[::-1]:
            print(i,end='->')
        print('None')

def main():
    st = stack()
    n = int(input("Enter the no. of elements add "))
    for _ in range(n):
        val = int(input("Enter the val "))
        st.push(val)
    while True:
        print("""\n Stack Operations
        1 -> Push
        2 -> Pop
        3 -> Peek
        4 -> isEmpty
        5 -> Display
        default -> Exit """)

        option = int(input("Enter the No. to do the operation "))
        match option:
            case 1:
                print('\nPush Operation\n')
                val = int(input("Enter the Value to Push "))
                st.push(val)

            case 2:
                print('\nPop Operation\n')
                st.pop()


            case 3:
                print('\nPeek Operation\n')
                print("TOP ->",st.peek())

            case 4:
                print('\nisEmpty Operation\n')
                print(f"IsEmpty",st.isEmpty())

            case 5:
                print('\nDisplay Stack Operation\n')
                st.display()

            case _:
                break


if __name__ == '__main__':
    main()