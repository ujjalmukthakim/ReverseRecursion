def recursionReverse(str):
    if len(str) <=0 :
        return str
    return (str[1:]+str[0])



print(recursionReverse("abc"))