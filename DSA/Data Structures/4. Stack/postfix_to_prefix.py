def postfix_to_prefix(expression):
    stack = []

    for ch in expression:
        # If operand, push to stack
        if ch.isalnum():
            stack.append(ch)

        # If operator, pop two operands
        elif ch in ['+', '-', '*', '/', '^']:
            op2 = stack.pop()
            op1 = stack.pop()
            new_expr = ch + op1 + op2
            stack.append(new_expr)

    # Final prefix expression
    return stack.pop() if stack else ""


# Example usage
postfix_expr = "ABC*+DE/-"
print(postfix_to_prefix(postfix_expr))  # Expected: "-+A*BC/DE"



'''
Pseudocode:
PostfixToPrefix(expression):

    create empty stack S

    for each character ch in expression:

        if ch is an operand (letter or digit):
            push string(ch) onto S

        else if ch is an operator (+, -, *, /, ^):
            op2 = pop from S
            op1 = pop from S
            newExpr = ch + op1 + op2
            push newExpr onto S

    result = pop from S
    return result
'''