from entity.event import Event

class EventController:
    def __init__(self):
        self.events = []

    def create_event(self, name, date, time, location):
        event = Event(name, date, time, location)
        self.events.append(event)

    def view_events(self):
        return self.events
