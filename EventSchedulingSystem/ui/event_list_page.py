class EventListPage:
    def show_events(self, events):
        for i, event in enumerate(events):
            print(i, event.name, event.date, event.time, event.location)
