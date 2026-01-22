def prefix_to_infix(expression):
    stack = []

    # Scan from right to left
    for ch in reversed(expression):
        # If operand, push to stack
        if ch.isalnum():
            stack.append(ch)

        # If operator, pop two operands
        elif ch in ['+', '-', '*', '/', '^']:
            op1 = stack.pop()
            op2 = stack.pop()
            new_expr = "(" + op1 + ch + op2 + ")"
            stack.append(new_expr)

    # Final infix expression
    return stack.pop() if stack else ""


# Example usage
prefix_expr = "-+A*BC/DE"
print(prefix_to_infix(prefix_expr))  # Output: "((A+(B*C))-(D/E))"



'''
Pseudocode:
PrefixToInfix(expression):

    create empty stack S

    for each character ch in reversed(expression):

        if ch is an operand (letter or digit):
            push string(ch) onto S

        else if ch is an operator (+, -, *, /, ^):
            op1 = pop from S
            op2 = pop from S
            newExpr = "(" + op1 + ch + op2 + ")"
            push newExpr onto S

    result = pop from S
    return result
'''