class Node:
    def __init__(self,prev =None,data = None,next = None):
        self.prev = prev 
        self.data = data 
        self.next = next

class DLL:
    def __init__(self):
        self.head = None
        self.tail = None

    def insert_begin(self,data):
        if not self.head:
            node = Node(None,data,None)
            self.head = self.tail = node
            return
        node = Node(None,data,self.head)
        self.head.prev = node
        self.head = node

    def insert_end(self,data):
        if not self.head:
            self.insert_begin(data)
            return
        node = Node(self.tail,data,None)
        self.tail.next = node
        self.tail = node

    def delete_begin(self):
        if not self.head:
            print("Linked List is Empty")
            return
        if not self.head.next:
            self.head = self.tail = None
            return 
        self.head = self.head.next
        self.head.prev = None

    def delete_end(self):
        if not self.tail:
            self.delete_begin()
            return
        if not self.tail.prev:
            self.head = self.tail = None
            return 

        self.tail = self.tail.prev
        self.tail.next = None

    def delete_val(self,data):
        curr = self.traversal(data)
        if not curr:
            print("Element Not found")
            return 
        if curr == self.head:
            self.delete_begin()
            return
        if curr == self.tail:
            self.delete_end()
            return 
        curr.prev.next, curr.next.prev = curr.next, curr.prev

    def traversal(self,stop = None):
        if not self.head:
            return
        curr = self.head
        while curr:
            if curr.data == stop:
                return curr
            curr = curr.next

        return None

    def insert_after(self,target,data):
        curr = self.traversal(target)
        if not self.head:
            self.insert_begin(data)
            return
        if not curr:
            print("Target doesn't exits")
            return
        elif curr == self.tail:
            self.insert_end(data)
            return
        node = Node(curr,data,curr.next)
        curr.next.prev = curr.next = node


    def head_tail(self):
        if not self.head:
            print(f'\nhead -> {self.head}\ntail -> {self.tail}')
            return
        print(f'\nhead -> {self.head.data}\ntail -> {self.tail.data}')

    def display(self):
        print('*'*100)
        if not self.head:
            print("Linked List is empty") 
            return
        curr = self.head
        print('None <=>',end=' ')
        while curr:
            print(f"{curr.data} <=> ",end = '')
            curr = curr.next
        print('None')
        self.head_tail()
        print('*'*100)

def main():
    dl = DLL()
    n = int(input("Enter the no. of elements to add "))
    for _ in range(n):
        val = int(input("Enter the element :"))
        dl.insert_end(val)

    while True:
        print('''\nOperations in Single 
            1 -> Insertion at the begining
            2 -> Insertion at the end
            3 -> Insert after a val
            4 -> Delection at the begining
            5 -> Delection at the end
            6 -> Delection by value
            7 -> Traversal
            default -> exit''')
        option = int(input("Enter your desired no. "))
        match option:
            case 1:
                print("\nInsertion at the begining\n")
                val = int(input('Enter the val '))
                dl.insert_begin(val)

            case 2: 
                print("\nInsertion at the end\n")
                val = int(input('Enter the val '))
                dl.insert_end(val)
        
            case 3:
                print("\nInsertion after a value\n")
                target = int(input('Enter the target '))
                val = int(input("Enter the val "))
                dl.insert_after(target,val)

            case 4:
                print("\nDelection at the Begining \n")
                dl.delete_begin() 

            case 5:
                print("\nDelection at the End \n")
                dl.delete_end()

            case 6:
                print("\nDelection by value \n")
                val = int(input('Enter the val '))
                dl.delete_val(val)
    
            case 7:
                print("Traversing the Double Linked List")
                dl.display()
            case _:
                break 

if __name__ == '__main__':
    # main()
    d1 = DLL()
    d1.head_tail()


