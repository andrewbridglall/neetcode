class Solution:
    def calPoints(self, operations: List[str]) -> int:
        # init vars
        stack = []
        # iter thru operations
        for op in operations:
        # if str + append sum
            if op == "+":
                n = len(stack)
                res = stack[n-1] + stack[n-2]
                stack.append(res)
        # if str D append double
            elif op == "D":
                stack.append(2*stack[-1])
        # if str C pop
            elif op == "C":
                stack.pop()
        # if str alnum append to stack
            else:
                stack.append(int(op))
            
        # iter thru stack and sum
        # ret sum
        return sum(stack)