def postfix_to_infix(expression):
    stack = []

    for ch in expression:
        # If operand, push as a string
        if ch.isalnum():
            stack.append(ch)

        # If operator, pop two operands and form "(op1 op op2)"
        elif ch in ['+', '-', '*', '/', '^']:
            op2 = stack.pop()
            op1 = stack.pop()
            new_expr = "(" + op1 + ch + op2 + ")"
            stack.append(new_expr)

    # Final infix expression
    return stack.pop() if stack else ""


# Example usage
postfix_expr = "ABC*+DE/ -"
print(postfix_to_infix(postfix_expr))  # Expected: "((A+(B*C))-(D/E))"



'''
Pseudocode:
PostfixToInfix(expression):

    create empty stack S

    for each character ch in expression:

        if ch is an operand (letter or digit):
            push string(ch) onto S

        else if ch is an operator (+, -, *, /, ^):
            op2 = pop from S
            op1 = pop from S
            newExpr = "(" + op1 + ch + op2 + ")"
            push newExpr onto S

    // at the end, stack should have only one element
    result = pop from S
    return result
'''