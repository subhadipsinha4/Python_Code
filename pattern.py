def check(p):
    for i in range(0, len(p)):
        if p[i]=='(' or p[i]=='{' or p[i]=='[':
            stack.append(p[i])
        else:
            if not p:
                return False
            top=stack.pop()
            if (p[i]==')' and top!='(') or (p[i]=='}' and top!='{') or (p[i]==']' and top!='['):
                return False
    if not stack:
        return True
    return False


text=["(){}[]","({[]})","{[()]}","([]{}"]
stack=[]

for i in range(0, len(text)):
    print("Is valid pattern: ",check(text[i]))

