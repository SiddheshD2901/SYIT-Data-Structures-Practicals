""" Practical 13(b) - Infix to Postfix and Prefix """

def precedence(operator):
    if operator == '^':
        return 3
    elif operator == '*' or operator == '/':
        return 2
    elif operator == '+' or operator == '-':
        return 1
    else:
        return 0

def infix_to_postfix(expression):
    stack = []
    postfix = ""
    for ch in expression:
        if ch.isalnum():
            postfix += ch
        elif ch == '(':
            stack.append(ch)
        elif ch == ')':
            while stack and stack[-1] != '(':
                postfix += stack.pop()
            if stack:
                stack.pop()
        else:
            while stack and stack[-1] != '(' and precedence(stack[-1]) >= precedence(ch):
                postfix += stack.pop()
            stack.append(ch)
    while stack:
        postfix += stack.pop()
    return postfix

def infix_to_prefix(expression):
    stack = []
    prefix = ""
    for ch in reversed(expression):
        if ch.isalnum():
            prefix += ch
        elif ch == ')':
            stack.append(ch)
        elif ch == '(':
            while stack and stack[-1] != ')':
                prefix += stack.pop()
            if stack:
                stack.pop()
        else:
            while stack and stack[-1] != ')' and precedence(stack[-1]) > precedence(ch):
                prefix += stack.pop()
            stack.append(ch)
    while stack:
        prefix += stack.pop()
    return prefix[::-1]

expression = input("Enter infix expression: ")
print("Postfix:", infix_to_postfix(expression))
print("Prefix:", infix_to_prefix(expression))
