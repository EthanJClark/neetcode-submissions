class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        nums = []
        funcs = {
            "+": self.add,
            "-": self.sub,
            "*": self.mul,
            "/": self.div,
        }

        for i in tokens:
            if i not in funcs.keys():
                nums.append(i)
            else:
                n2 = int(nums.pop())
                n1 = int(nums.pop())
                res = funcs[i](n1,n2)
                nums.append(res)

        return int(nums[0])


    def add(self, n1, n2):
        return n1 + n2

    def sub(self, n1, n2):
        return n1-n2

    def mul(self, n1, n2):
        return n1*n2
    
    def div(self, n1, n2):
        return n1/n2