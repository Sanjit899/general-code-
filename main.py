def func1():
    a=[45,68,70,89,90,44,12,6,55,78]
    ls=[]
    for num in a:
        if num%2==0 and num not in ls:
            ls.append(num)
    print(ls)

func1()
    

