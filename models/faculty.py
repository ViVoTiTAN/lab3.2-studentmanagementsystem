class Faculty:
    def __init__(self, name, abbreviation, study_field):
        self.name = name
        self.abbreviation = abbreviation
        self.study_field = study_field
        self.students = []

    def add_student(self, student):
        self.students.append(student)

    def graduate_student(self, email):
        for student in self.students:
            if student.email == email:
                student.is_graduated = True
                return True
        return False

    def get_enrolled_students(self):
        return [s for s in self.students if not s.is_graduated]

    def get_graduated_students(self):
        return [s for s in self.students if s.is_graduated]

    def has_student(self, email):
        return any(s.email == email for s in self.students)

    def __str__(self):
        return f"{self.name} ({self.abbreviation}) - {self.study_field.value}"