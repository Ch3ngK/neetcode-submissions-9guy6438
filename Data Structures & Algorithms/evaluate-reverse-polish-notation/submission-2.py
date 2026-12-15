class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stack = []
        for i in range(len(tokens)):
            if (tokens[i] not in "+-*/"):
                stack.append(int(tokens[i]))
            else:
                opr = tokens[i]
                op1 = stack.pop()
                op2 = stack.pop()
                if opr == '*':
                    res = op2 * op1
                elif opr == '+':
                    res = op2 + op1
                elif opr == '-':
                    res = op2 - op1
                else:
                    res = int(op2 / op1)
                stack.append(res)

        finalRes = stack.pop()
        return finalRes
