class Vacancy:
    name: str
    link: str
    salary: int
    currency: str
    description: str

    def __init__(self, name, link, salary, currency, description):
        self.name = name
        self.link = link
        self.salary = self._validate_salary(salary)
        self.currency = currency
        self.description = description

    def _validate_salary(self, salary):
        if salary is None:
            return 0
        try:
            return int(float(salary))
        except (ValueError, TypeError):
            return 0

    def __lt__(self, other):
        return self.salary < other.salary

    def __gt__(self, other):
        return self.salary > other.salary

    def __eq__(self, other):
        return self.salary == other.salary
