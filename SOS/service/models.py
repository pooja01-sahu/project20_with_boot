from django.db import models

# Create your models here.
from django.db import models

class DropdownItem:
    def get_key(self):
        raise NotImplementedError

    def get_value(self):
        raise NotImplementedError


# Create your models here.
class Role(DropdownItem, models.Model):
    name = models.CharField(max_length=100)
    description = models.CharField(max_length=500)

    def get_key(self):
        return self.id

    def get_value(self):
        return self.name

    class Meta:
        db_table = "SOS_ROLE"

class User(DropdownItem, models.Model):
    firstName = models.CharField(max_length=50)
    lastName = models.CharField(max_length=50)
    login = models.EmailField(unique=True)
    password = models.CharField(max_length=20)
    dob = models.DateField(null=True, blank=True)
    role_id = models.IntegerField()
    role_Name = models.CharField(max_length=50)
    mobileNumber = models.CharField(max_length=15)
    gender = models.CharField(max_length=10, default="Male")
    photo = models.CharField(max_length=200, blank=True, default="")

    def get_key(self):
        return self.id

    def get_value(self):
        return f"{self.firstName} {self.lastName}"

    class Meta:
        db_table = "SOS_USER"


class College(DropdownItem, models.Model):
    name = models.CharField(max_length=50)
    address = models.CharField(max_length=50)
    state = models.CharField(max_length=50)
    city = models.CharField(max_length=20)
    phoneNumber = models.CharField(max_length=20)

    def get_key(self):
        return self.id

    def get_value(self):
        return self.name

    class Meta:
        db_table = "SOS_COLLEGE"


class BaseModel(models.Model):
    def to_json(self):
        data = {}
        return data


class Course(DropdownItem, models.Model):
    name = models.CharField(max_length=50)
    description = models.CharField(max_length=100)
    duration = models.CharField(max_length=100)

    def get_key(self):
        return self.id

    def get_value(self):
        return self.name

    def to_json(self):
        data = {
            "id": self.id,
            "name": self.name,
            "description": self.description,
            "duration": self.duration,
        }
        return data

    class Meta:
        db_table = "SOS_COURSE"


class Faculty(DropdownItem, models.Model):
    firstName = models.CharField(max_length=50)
    lastName = models.CharField(max_length=50)
    email = models.EmailField()
    mobileNumber = models.CharField(max_length=20)
    address = models.CharField(max_length=50)
    gender = models.CharField(max_length=50)
    dob = models.DateField(null=True, blank=True)
    college_ID = models.IntegerField()
    collegeName = models.CharField(max_length=50)
    subject_ID = models.IntegerField()
    subjectName = models.CharField(max_length=50)
    course_ID = models.IntegerField()
    courseName = models.CharField(max_length=50)

    def get_key(self):
        return self.id

    def get_value(self):
        return f"{self.firstName} {self.lastName}"

    class Meta:
        db_table = "SOS_FACULTY"


class Marksheet(DropdownItem, models.Model):
    rollNumber = models.CharField(max_length=50, unique=True)
    name = models.CharField(max_length=50)
    physics = models.IntegerField()
    chemistry = models.IntegerField()
    maths = models.IntegerField()
    year = models.IntegerField()
    student_id = models.IntegerField()

    def get_key(self):
        return self.id

    def get_value(self):
        return f"{self.name} - {self.rollNumber}"

    @property
    def total(self):
        return self.physics + self.chemistry + self.maths

    @property
    def percentage(self):
        return round((self.total / 300) * 100, 2)

    class Meta:
        db_table = "SOS_MARKSHEET"


class Student(DropdownItem, models.Model):
    firstName = models.CharField(max_length=50)
    lastName = models.CharField(max_length=50)
    dob = models.DateField(null=True, blank=True)
    mobileNumber = models.CharField(max_length=20)
    email = models.EmailField()
    college_ID = models.IntegerField()
    collegeName = models.CharField(max_length=50)

    def get_key(self):
        return self.id

    def get_value(self):
        return f"{self.firstName} {self.lastName}"

    class Meta:
        db_table = "SOS_STUDENT"


class Subject(DropdownItem, models.Model):
    subjectName = models.CharField(max_length=50)
    subjectDescription = models.CharField(max_length=50)
    course_ID = models.IntegerField()
    courseName = models.CharField(max_length=50)

    def get_key(self):
        return self.id

    def get_value(self):
        return self.subjectName

    class Meta:
        db_table = "SOS_SUBJECT"


class TimeTable(DropdownItem, models.Model):
    examTime = models.DateTimeField()
    examDate = models.DateField()
    subject_ID = models.IntegerField()
    subjectName = models.CharField(max_length=50)
    course_ID = models.IntegerField()
    courseName = models.CharField(max_length=50)
    semester = models.CharField(max_length=50)

    def get_key(self):
        return self.id

    def get_value(self):
        return (
            f"{self.courseName} - {self.subjectName} - {self.examDate} {self.examTime}"
        )

    class Meta:
        db_table = "SOS_TIMETABLE"
