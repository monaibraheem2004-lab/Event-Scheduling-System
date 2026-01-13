from ui.login_page import LoginPage
from ui.event_form import EventForm
from ui.event_list_page import EventListPage
from control.event_controller import EventController

login = LoginPage()
if login.show():
    controller = EventController()
    form = EventForm()
    list_page = EventListPage()

    data = form.get_data()
    controller.create_event(*data)
    list_page.show_events(controller.view_events())
