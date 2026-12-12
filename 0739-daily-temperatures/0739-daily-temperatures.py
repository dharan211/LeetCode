class Solution:
    def dailyTemperatures(self, temperatures: list[int]) -> list[int]:
        temps = temperatures
        arr = [0] * len(temps)
        stack = []

        for i,t in enumerate(temps):
            while stack and stack[-1][0] < t:
                a, b = stack.pop()
                arr[b] = i - b

            stack.append((t,i))
        
        return arr
        