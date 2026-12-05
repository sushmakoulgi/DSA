
from collections import defaultdict,deque

class ClickCounter:
    def __init__(self) -> None:
        self.click_tracker=deque()
        self.max_clicks_allowed=5
        self.time_window=10

    def count_clicks(self):
        return len(self.click_tracker)


    def click(self, timestamp) -> bool:
        self.evict_old(timestamp)
        if self.count_clicks()< self.max_clicks_allowed:
            self.click_tracker.append(timestamp)
            return True
        else:
            return False

    def evict_old(self,timestamp,):
        oldtime= timestamp-self.time_window
        old_keys=[]
        for key in self.click_tracker:
            if key <oldtime:
                old_keys.append(key)

        for key in old_keys:
            self.click_tracker.remove(key)



c=ClickCounter()
print(c.click(1))
print(c.click_tracker)
print(c.click(7))
print(c.click_tracker)
print(c.click(10))
print(c.click_tracker)
print(c.click(12))
print(c.click_tracker)



        
            


