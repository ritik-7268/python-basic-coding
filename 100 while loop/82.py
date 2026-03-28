n=int(input("Enter a four digit number: "))
sum_ext=0
sum_med=0
i=0
while i<len(str(n)):
    sum_ext=int(n[0])+int(n[-1])
    sum_med=int(n[1])+int(n[1:-1])
    