class multiplierlist:
    def __init__(self, num1):
        self.num1 = num1
        
    def multiplier(self):
        counter = 0
        mult = 0
        while True:
            result = self.num1 * mult
            print(f"{self.num1}x {mult} = {result}")
            mult += 1
            counter += 1
            if counter == 11:
                break

A = multiplierlist(5)
A.multiplier()
