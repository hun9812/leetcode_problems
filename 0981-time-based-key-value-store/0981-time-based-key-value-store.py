class TimeMap:

    def __init__(self):
        self.time_dict = {}
        
    def set(self, key: str, value: str, timestamp: int) -> None:
        if key not in self.time_dict:
            self.time_dict[key] = [[timestamp, value]]
        else:
            self.time_dict[key].append([timestamp, value])

    def get(self, key: str, timestamp: int) -> str:
        if key not in self.time_dict:
            return ""

        cur_key_tlst = self.time_dict[key]
        if cur_key_tlst[0][0] > timestamp:
            return ""

        start, end = 0, len(cur_key_tlst)-1
        while start <= end:
            mid = (start + end) // 2
            if cur_key_tlst[mid][0] <= timestamp:
                start = mid + 1
            else:
                end = mid - 1

        return cur_key_tlst[end][1]
        


# Your TimeMap object will be instantiated and called as such:
# obj = TimeMap()
# obj.set(key,value,timestamp)
# param_2 = obj.get(key,timestamp)