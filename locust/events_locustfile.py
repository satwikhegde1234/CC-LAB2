from locust import HttpUser, task, between

class EventsUser(HttpUser):
    wait_time = between(0.5, 0.7)

    @task
    def view_events(self):
        self.client.get("/events?user=locust_user")
