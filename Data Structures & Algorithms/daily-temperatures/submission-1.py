class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        result = [0] * len(temperatures)
        stack = []  # Stores indices of days waiting for a warmer temperature

        for i, curr_temp in enumerate(temperatures):
            # While today is warmer than the day at the top of the stack
            while stack and temperatures[stack[-1]] < curr_temp:
                prev_day = stack.pop()
                result[prev_day] = i - prev_day  # Days waited
                
            stack.append(i)

        return result
