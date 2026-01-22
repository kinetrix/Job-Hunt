def infix_to_postfix(expression):
    # Helper functions
    def precedence(op):
        if op == '+' or op == '-':
            return 1
        if op == '*' or op == '/':
            return 2
        if op == '^':
            return 3
        return 0

    def is_operator(ch):
        return ch in ['+', '-', '*', '/', '^']

    stack = []      # acts as our operator stack
    postfix = ""    # result

    for ch in expression:
        # If operand (letter or digit) -> add directly to output
        if ch.isalnum():
            postfix += ch

        # If '(' -> push to stack
        elif ch == '(':
            stack.append(ch)

        # If ')' -> pop until '('
        elif ch == ')':
            while stack and stack[-1] != '(':
                postfix += stack.pop()
            if stack and stack[-1] == '(':
                stack.pop()  # discard '('

        # If operator
        elif is_operator(ch):
            while (stack and is_operator(stack[-1]) and
                   (precedence(stack[-1]) > precedence(ch) or
                    (precedence(stack[-1]) == precedence(ch) and ch != '^'))):
                postfix += stack.pop()
            stack.append(ch)

    # Pop all remaining operators
    while stack:
        postfix += stack.pop()

    return postfix


# Example usage
expr = "A+(B*C-(D/E^F)*G)*H"
print(infix_to_postfix(expr))  # Expected: ABC*DEF^/G*-H*+



'''
Pseudo Code:
InfixToPostfix(expression):
    create empty stack S
    postfix = empty string

    define function Precedence(op):
        if op == '+' or op == '-': return 1
        if op == '*' or op == '/': return 2
        if op == '^':              return 3
        return 0

    define function IsOperator(ch):
        return (ch == '+' or ch == '-' or ch == '*' or ch == '/' or ch == '^')

    for each character ch in expression:
        if ch is an operand (letter or digit):
            append ch to postfix

        else if ch == '(':
            push ch onto S

        else if ch == ')':
            while S is not empty and top of S != '(':
                append pop from S to postfix
            pop '(' from S  // discard it

        else if IsOperator(ch):
            while S is not empty AND
                  top of S is an operator AND
                  ( Precedence(top of S) > Precedence(ch)
                    OR
                    (Precedence(top of S) == Precedence(ch) AND ch != '^') ):
                append pop from S to postfix
            push ch onto S

    // pop all remaining operators from stack
    while S is not empty:
        append pop from S to postfix

    return postfix
'''