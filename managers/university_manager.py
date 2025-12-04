from models.faculty import Faculty
from models.study_field import StudyField
from managers.logger import Logger
from managers.data_manager import DataManager

class UniversityManager:
    def __init__(self):
        self.faculties = DataManager.load_data()

    def create_faculty(self, name, abbr, field_str):
        try:
            field = StudyField(field_str)
            new_faculty = Faculty(name, abbr, field)
            self.faculties.append(new_faculty)
            Logger.log(f"Faculty created: {name} ({abbr})")
            print(f"Faculty {abbr} created successfully.")
        except ValueError:
            print(f"Error: {field_str} is not a valid StudyField.")

    def find_faculty(self, abbr):
        for f in self.faculties:
            if f.abbreviation == abbr:
                return f
        return None

    def get_student_faculty(self, email):
        for f in self.faculties:
            if f.has_student(email):
                return f
        return None

    def save_state(self):
        DataManager.save_data(self.faculties)