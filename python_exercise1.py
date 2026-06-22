numbers = [2, 4, 5, 2, 12, 44, 5, 1, 2, 3]
seen = set()
def checkdups():
    seen_list = []
    for i in numbers:
        if i in seen:
            if i not in seen_list:    
                seen_list.append(i)
        seen.add(i)
    return seen_list

while True:
    choice = input("enter what you wanna do:")
    choice = choice.lower()
    match choice:
        case "a":
            print("length of the list is: ",len(numbers))
        case "b":
            print("first 3 numbers of the list: ",numbers[0:3])
        case "c":
            sum = 0
            for i in numbers:
                if i%2!=0:
                    sum+=i
            print("sum of odd numbers is: ",sum)
        case "d":
            print("Number of duplicate numbers in list: ",checkdups())
        case "e":
            ans = []
            checkdups()
            for i in seen:
                ans.append(i)
            print("list without duplicate numbers is: ",ans)
        case "quit":
            break
        case _:
            print("invalid choice")