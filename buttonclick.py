
from collections import defaultdict

class ClickCounter:
    def __init__(self) -> None:
        self.click_tracker=defaultdict(int)
        self.max_clicks_allowed=5
        self.time_window=10

    def count_clicks(self):
        click=0
        for key in self.click_tracker:
            click=click+self.click_tracker[key]

        return click


    def click(self, timestamp) -> bool:
        self.evict_old(timestamp)
        if self.count_clicks()< self.max_clicks_allowed:
            self.click_tracker[timestamp]=self.click_tracker[timestamp]+1
            return True
        else:
            return False

    def evict_old(self,timestamp,):
        oldtime= timestamp-self.time_window
        old_keys=[]
        for key in self.click_tracker.keys():
            if key <oldtime:
                old_keys.append(key)

        for key in old_keys:
            del self.click_tracker[key]


        
            


