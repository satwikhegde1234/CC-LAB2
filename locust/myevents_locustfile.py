from locust import HttpUser, task, between

class MyEventsUser(HttpUser):
    wait_time = between(0.5, 0.7)

    @task
    def view_my_events(self):
        self.client.get("/my-events?user=locust_user")
