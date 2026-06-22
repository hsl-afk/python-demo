from functools import reduce

class Number:
    def __init__(self, numbers):
        self.numbers = numbers

    def get(self):
        return self.numbers
    
    def change_original_values(self, func = lambda x:x*2):
        new_val = list(map(func,self.numbers))
        return new_val
    
    def filter_values(self, func = lambda x: x%2==0):
        new_val = list(filter(func,self.numbers))
        return new_val
    
    def compound_the_numbers(self, func = lambda a,b:a+b):
        ans = reduce(func,self.numbers)
        return ans
    
    def sort(self):
        return sorted(self.numbers)
        



if __name__ == "__main__":
    numbers = [2, 5, 1, 66, 22, 11, 10]

    n1 = Number(numbers)

    print("Numbers: ", n1.get())

    print("New values: ",n1.change_original_values(func = lambda x:x*2))

    print("Filtered values:", n1.filter_values(func=lambda x:x%2==0))

    print("Compounded value:", n1.compound_the_numbers(func = lambda a,b:a+b))

    print("Sorted list:", n1.sort())