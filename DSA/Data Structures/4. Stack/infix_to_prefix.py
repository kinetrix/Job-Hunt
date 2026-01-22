def infix_to_prefix(expression):
    # Helper: precedence of operators
    def precedence(op):
        if op == '+' or op == '-':
            return 1
        if op == '*' or op == '/':
            return 2
        if op == '^':
            return 3
        return 0

    # Helper: check if character is operator
    def is_operator(ch):
        return ch in ['+', '-', '*', '/', '^']

    # Helper: infix to postfix (same as before)
    def infix_to_postfix(expr):
        stack = []
        postfix = ""

        for ch in expr:
            # Operand: add directly to output
            if ch.isalnum():
                postfix += ch

            # Left parenthesis
            elif ch == '(':
                stack.append(ch)

            # Right parenthesis
            elif ch == ')':
                while stack and stack[-1] != '(':
                    postfix += stack.pop()
                if stack and stack[-1] == '(':
                    stack.pop()  # discard '('

            # Operator
            elif is_operator(ch):
                while (stack and is_operator(stack[-1]) and
                       (precedence(stack[-1]) > precedence(ch) or
                        (precedence(stack[-1]) == precedence(ch) and ch != '^'))):
                    postfix += stack.pop()
                stack.append(ch)

        # Pop remaining operators
        while stack:
            postfix += stack.pop()

        return postfix

    # ----- MAIN LOGIC FOR INFIX TO PREFIX -----

    # 1. Reverse the expression
    rev = expression[::-1]

    # 2. Swap '(' with ')' and vice versa
    modified = ""
    for ch in rev:
        if ch == '(':
            modified += ')'
        elif ch == ')':
            modified += '('
        else:
            modified += ch

    # 3. Convert this modified expression to postfix
    postfix = infix_to_postfix(modified)

    # 4. Reverse postfix to get prefix
    prefix = postfix[::-1]

    return prefix


# Example usage
expr = "A+(B*C-(D/E^F)*G)*H"
print(infix_to_prefix(expr))  # Expected: +A-*BC*-/DEF^GH




'''
Pseudocode:
InfixToPrefix(expression):

    define function Precedence(op):
        if op == '+' or op == '-': return 1
        if op == '*' or op == '/': return 2
        if op == '^':              return 3
        return 0

    define function IsOperator(ch):
        return (ch == '+' or ch == '-' or ch == '*' or ch == '/' or ch == '^')

    define function InfixToPostfix(expr):
        create empty stack S
        postfix = empty string

        for each character ch in expr:
            if ch is an operand (letter or digit):
                append ch to postfix

            else if ch == '(':
                push ch onto S

            else if ch == ')':
                while S is not empty and top of S != '(':
                    append pop from S to postfix
                pop '(' from S   // discard it

            else if IsOperator(ch):
                while S is not empty AND
                      top of S is an operator AND
                      ( Precedence(top of S) > Precedence(ch)
                        OR
                        (Precedence(top of S) == Precedence(ch) AND ch != '^') ):
                    append pop from S to postfix
                push ch onto S

        while S is not empty:
            append pop from S to postfix

        return postfix


    // MAIN LOGIC FOR INFIX TO PREFIX

    1. reverse the string "expression" → call it "rev"
    2. for each character in "rev":
           if character == '(' replace with ')'
           else if character == ')' replace with '('
    3. postfix = InfixToPostfix(rev)
    4. prefix = reverse(postfix)
    5. return prefix
'''