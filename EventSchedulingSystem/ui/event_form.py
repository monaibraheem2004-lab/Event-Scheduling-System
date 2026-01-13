class EventForm:
    def get_data(self):
        name = input("Event name: ")
        date = input("Event date: ")
        time = input("Event time: ")
        location = input("Event location: ")
        return name, date, time, location
