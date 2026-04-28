class Stack:
    def __init__(self, item_type, amount, max_size=64):
        self.item_type = item_type
        self.amount = amount
        self.max_size = max_size
        
    def __str__(self):
        return f'{self.amount}'
    
    
    def add(self, other):
            if self.item_type != other.item_type:
                return

            # Naive
            # self.amount += other.amount
            # other.amount = 0

            new_amount = self.amount + other.amount
            if new_amount > self.max_size:
                self.amount = self.max_size
                other.amount = new_amount - self.max_size
            else:
                self.amount = new_amount
                other.amount = 0


        
s1 = Stack('Stone', 40)
s2 = Stack('Stone', 30)
s3 = Stack('Dirt', 20)
s4 = Stack('Egg', 10, 16)




