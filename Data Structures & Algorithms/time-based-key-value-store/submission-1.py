class TimeMap:

    def __init__(self):
        self.store = {}

    def set(self, key: str, value: str, timestamp: int) -> None:
        if key not in self.store:
            self.store[key] = []
        
        self.store[key].append([value, timestamp])

    def get(self, key: str, timestamp: int) -> str:
        res = "" 
        l, r = 0, len(self.store.get(key, [])) - 1 
        while l <= r: 
            m = (l + r) // 2 
            if timestamp == self.store[key][m][1]:
                res = self.store[key][m][0]
                break
            elif timestamp > self.store[key][m][1]:
                l = m + 1 
                res = self.store[key][m][0]
            else: 
                r = m - 1 
        return res 

