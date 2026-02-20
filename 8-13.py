tickets = input().split()


for digit in range(len(tickets)):
    ticket = tickets[digit]
    
    if len(ticket) % 2 == 0:
        mid = len(ticket) // 2
        sum1 = sum(int(digits) for digits in ticket[:mid])
        sum2 = sum(int(digits) for digits in ticket[mid:])
        
        if sum1 == sum2:
            print(digit + 1)  
            break
