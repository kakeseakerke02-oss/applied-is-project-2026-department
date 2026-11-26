"""ЛР №8 жүктемелік тесті. Тек оқу жобасының localhost/Docker API-ына арналған."""

from locust import HttpUser, between, task


class AssessmentFundUser(HttpUser):
    """Қорды қарайтын қолданушы: тек GET сұраныстарын орындайды, деректерді өзгертпейді."""

    wait_time = between(0.2, 1.0)

    @task(4)
    def list_tools(self):
        self.client.get("/assessment-tools", name="/assessment-tools")

    @task(2)
    def find_sql_tools(self):
        self.client.get("/assessment-tools?search=SQL", name="/assessment-tools?search=[term]")

    @task(1)
    def get_references(self):
        self.client.get("/reference-data", name="/reference-data")

    @task(1)
    def get_one_tool(self):
        self.client.get("/assessment-tools/1", name="/assessment-tools/[id]")
