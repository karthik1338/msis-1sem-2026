class Node:
    def __init__(self,data,next = None):
        self.data = data
        self.next = next

class stack:
    def __init__(self):
        self.top = None

    def isEmpty(self):
        return not self.top or not self.top.next

    def push(self,data):
        node = Node(data,self.top) 
        self.top = node


    def pop(self):
        if self.isEmpty():
            print("Stack is Empty")
            return
        print(f"Element {self.top.data} is poped")
        temp = self.top
        self.top = self.top.next
        temp.next = None
         

    def peek(self):
        return self.top.data if self.top else "Stack is Empty"

    def display(self):
        if not self.top :
            print("Stack is Empty")
            return

        curr = self.top
        while curr:
            print(curr.data,end='->')
            curr = curr.next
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