from collections import deque
class special_Stack_Queue:
    def __init__(self):
        self.queue = deque()

    def pop(self):
        return self.queue.popleft()

    def shuffle(self):
        n = len(self.queue)
        for i in range(n-1,1):
            self.queue[i],self.queue[i-1] = self.queue[i-1],self.queue[i]

    def push(self,x):
        self.queue.append(x)
        self.shuffle()

    def display(self):
        print(self.queue)


x = special_Stack_Queue()
while True:
    n = input(f"1.push\
          2.pop\
          3.display")

    match(int(n)):
        case 1:
            val = int(input("Enter the val"))
            x.push(val)
        case 2:
            x.pop()

        case 3:
            x.display()

        case _:
            print("exit")
            break