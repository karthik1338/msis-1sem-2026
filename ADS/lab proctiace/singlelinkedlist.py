class node:
    def __init__(self,data):
        self.data = data
        self.next = None

class sll:
    def __init__(self):
        self.head = None

    def insert_beg(self,data):
        newnode = node(data)
        if self.head == None:
            self.head = newnode
            return True

        newnode.next = self.head
        self.head = newnode
        return True

    def insert_end(self,data):
        newnode = node(data)
        if self.head == None:
            self.head = newnode
            return True

        temp = self.head
        while temp.next:
            temp = temp.next

        temp.next = newnode
        return True

    def insert_pos(self,data,pos):
        if pos<0: return False
        if pos == 0 : return self.insert_beg(data)
        newnode = node(data)
        temp = self.head
        while temp:
            if pos == 0:
                temp.next, newnode.next = newnode, temp.next.next 
                return True
            pos-=1
            temp = temp.next
        return False
        

    def delete_beg(self):
        if self.head == None: return False

        self.head = self.head.next
        return True

    def delete_val(self,val):
        if self.head == None: return False
        if self.head.data == val: return self.delete_beg()
        temp = self.head
        while temp and temp.next:
            if temp.next.data == val:
                temp.next = temp.next.next
                return True
            temp= temp.next

        return False

    def search(self,data):
        temp = self.head
        count = 0
        while temp:
            if temp.data == data:
                return count
            count+=1
            temp = temp.next

        return False

    def traversal(self):
        temp = self.head
        while temp:
            print(f'{temp.data}',end="->")
            temp = temp.next
        print("None")


def main():
    sl = sll()
    print("Linked list is empty add Some Element")
    while True:
        x = int(input("""
        1 -> insert at begining
        2 -> insert at end
        3 -> insert at position
        4 -> delete at begining
        5 -> delete value
        6 -> search value position
        7 -> Traverse linked list
        # -> exit(Any NO.)
"""))
        match x:
            case 1:
                data = int(input("Enter the data"))
                print(sl.insert_beg(data))
            case 2:
                data = int(input("Enter the data"))
                print(sl.insert_end(data))
            case 3:
                data = int(input("Enter the data"))
                pos = int(input("Enter the position"))
                print(sl.insert_pos(data,pos))
            case 4:
                print(sl.delete_beg())
            case 5:
                data = int(input("Enter the val to delete"))
                print(sl.delete_val(data))
            case 6:
                data = int(input("Enter the data to search"))
                print(sl.search(data))
            case 7:
                sl.traversal()
            case _:
                print('',"PROGRAM EXITING","",sep='*'*50) 
                return True                      

if __name__ == "__main__":
    main()