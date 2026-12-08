class queue:
    def __init__(self,n):
        self.n = n
        self.items = [None]*n
        # [None,None,1,2,3,5,6,7,9,None]
        self.front =0
        self.rear = 8

    def enqueue(self,data):
        self.rear = (self.rear+1)%self.n
        self.items[self.rear] = data 

    def dequeue(self):
        if self.front == self.rear:
            print("Queue is empty")
            return
        

def main():
    q1 = queue(10)
    print(q1.enqueue(10))
    ...


if __name__ == "__main__":
    main()