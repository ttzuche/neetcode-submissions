class TimeMap:

    def __init__(self):
        self.store = {}

    def set(self, key: str, value: str, timestamp: int) -> None:
        if key not in self.store:
            self.store[key] = []
        
        self.store[key].append((timestamp, value))

    def get(self, key: str, timestamp: int) -> str:
        # we can look into the key, and do binary search according to timestamp. as time stamp is ascending order.
        if key not in self.store:
            return ""


        left = 0
        values = self.store[key]
        right = len(values) - 1
        result = ""
        # We have to find the largest t that is <= timestamp
        while left <= right:
            mid = left + (right - left) // 2
            mid_time, mid_value = values[mid]
            if mid_time <= timestamp:
                result = mid_value
                left = mid + 1
            else:
                right = mid - 1
        
        return result
        

    

            



        
