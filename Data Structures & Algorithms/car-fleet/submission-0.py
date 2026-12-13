class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        cars = list(zip(position, speed))
        # print(cars)
        cars.sort(reverse=True)
        # print(cars)
        time_to_target = []
        for car in cars:
            time = (target - car[0] ) / car[1]
            time_to_target.append(time)
        
        # print(time_to_target)
        stack = []
        for time in time_to_target:
            if not stack:
                stack.append(time)
            if stack and stack[-1] < time:
                stack.append(time)
        
        return len(stack)

