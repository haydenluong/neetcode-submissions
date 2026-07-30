class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        # LIFO
        arr = []
        temp = 0
        res = 0
        for i in tokens: 
            temp = 0
            if i in "+-*/": 
                # [1] -> pop 2
                a = int(arr.pop())
                b = int(arr.pop())
                if i == "+": 
                    temp = a + b
                elif i == "-":
                    temp = b - a
                elif i == "*":
                    temp = a * b
                else:
                    temp = int(b/a)
                arr.append(temp)
            else: 
                arr.append(i)
    
        return int(arr.pop()) 
