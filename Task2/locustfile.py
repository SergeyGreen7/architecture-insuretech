import os

from locust import HttpUser, between, task


class WebsiteUser(HttpUser):
    wait_time = between(1, 5)

    def on_start(self):
        if os.getenv("TASK2_FRESH_CONNECTIONS") == "1":
            self.client.headers["Connection"] = "close"

    @task
    def index(self):
        self.client.get("/", timeout=5)
