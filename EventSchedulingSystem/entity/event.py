# entity/event.py

class Event:
    def __init__(self, name, date, time, location):
        self.name = name
        self.date = date
        self.time = time
        self.location = location

    def update_event(self, name, date, time, location):
        self.name = name
        self.date = date
        self.time = time
        self.location = location
