class Employee:
    def __init__(self, salary_uzs):
        self._salary_uzs = salary_uzs

    @property
    def salary_usd(self):
        return self._salary_uzs / 12000

    @salary_usd.setter
    def salary_usd(self, value):
        self._salary_uzs = value * 12000


worker = Employee(12_000_000)
print(f"Ish haqi (UZS): {worker._salary_uzs}")
print(f"Ish haqi (USD): {worker.salary_usd}")

worker.salary_usd = 2000
print(f"Yangilangan ish haqi (UZS): {worker._salary_uzs}")
