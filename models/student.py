class Student:
    def __init__(self, first_name, last_name, email, enrollment_date, birth_date):
        self.first_name = first_name
        self.last_name = last_name
        self.email = email
        self.enrollment_date = enrollment_date
        self.birth_date = birth_date
        self.is_graduated = False

    def __str__(self):
        status = "Graduated" if self.is_graduated else "Enrolled"
        return f"{self.first_name} {self.last_name} ({self.email}) - {status}"