from django.shortcuts import render
from .BaseCtl import BaseCtl
from service.service.FacultyService import FacultyService
from ..utility.DataValidator import DataValidator
from service.models import Faculty
from service.service.CollegeService import CollegeService
from service.service.CourseService import CourseService

from ..utility.HtmlUtility import HtmlUtility
from service.service.SubjectService import SubjectService


class FacultyCtl(BaseCtl):

    def preload(self, request):
        college_list = CollegeService().search({})
        course_list = CourseService().search({})
        subject_List = SubjectService().search({})
        gender_list = ["Male", "Female"]

        self.preload_data["college_list"] = college_list
        self.preload_data["course_list"] = course_list
        self.preload_data["gender_list"] = gender_list
        self.preload_data["subject_list"] = subject_List

        self.preload_data["college_select"] = HtmlUtility.get_list_from_beans(
            "college_ID",
            int(self.form.get("college_ID") or 0),
            college_list,
        )
        self.preload_data["course_select"] = HtmlUtility.get_list_from_beans(
            "course_ID",
            int(self.form.get("course_ID") or 0),
            course_list,
        )
        self.preload_data["gender_select"] = HtmlUtility.get_list_from_list(
            "gender", self.form.get("gender"), gender_list
        )

        self.preload_data["subject_select"] = HtmlUtility.get_list_from_beans(
            "subject_ID",
            int(self.form.get("subject_ID") or 0),
            subject_List,
        )

        return self.preload_data

    def request_to_form(self, requestForm):
        self.form['id'] = requestForm['id']
        self.form['firstName'] = requestForm['firstName']
        self.form['lastName'] = requestForm['lastName']
        self.form['email'] = requestForm['email']
        self.form['password'] = requestForm['password']
        self.form['address'] = requestForm['address']
        self.form['gender'] = requestForm['gender']
        self.form['dob'] = requestForm['dob']
        self.form["college_ID"] = requestForm.get("college_ID", 0)
        self.form["course_ID"] = requestForm.get("course_ID", 0)
        self.form["subject_ID"] = requestForm.get("subject_ID", 0)

    def model_to_form(self, obj):
        if (obj == None):
            return
        self.form['id'] = obj.id
        self.form['firstName'] = obj.firstName
        self.form['lastName'] = obj.lastName
        self.form['email'] = obj.email
        self.form['password'] = obj.password
        self.form['address'] = obj.password
        self.form['gender'] = obj.gender
        self.form['dob'] = obj.dob.strftime("%Y-%m-%d")
        self.form["dob"] = obj.dob.strftime("%Y-%m-%d") if obj.dob else ""
        self.form["college_ID"] = int(obj.college_ID) if obj.college_ID else 0
        self.form["course_ID"] = int(obj.course_ID) if obj.course_ID else 0
        self.form["subject_ID"] = int(obj.subject_ID) if obj.subject_ID else 0

    def form_to_model(self, obj):
        pk = int(self.form['id'])
        if (pk > 0):
            obj.id = pk
        obj.firstName = self.form['firstName']
        obj.lastName = self.form['lastName']
        obj.email = self.form['email']
        obj.password = self.form['password']
        obj.address = self.form['address']
        obj.dob = self.form['dob']
        obj.gender = self.form['gender']
        college_id = int(self.form.get("college_ID") or 0)
        obj.college_ID = college_id
        college = CollegeService().get(college_id) if college_id > 0 else None
        obj.collegeName = college.name if college else ""

        course_id = int(self.form.get("course_ID") or 0)
        obj.course_ID = course_id
        course = CourseService().get(course_id) if course_id > 0 else None
        obj.courseName = course.name if course else ""

        subject_id = int(self.form.get("subject_ID") or 0)
        obj.subject_ID = subject_id
        subject = SubjectService().get(subject_id) if subject_id > 0 else None
        obj.subjectName = subject.subjectName if subject else ""
        return obj

    def input_validation(self):
        super().input_validation()
        inputError = self.form['inputError']

        if (DataValidator.isNull(self.form['firstName'])):
            inputError['firstName'] = "First Name can not be null"
            self.form['error'] = True
        else:
            if (DataValidator.isalphacehck(self.form['firstName'])):
                inputError['firstName'] = "First Name contains only letters"
                self.form['error'] = True

        if (DataValidator.isNull(self.form['lastName'])):
            inputError['lastName'] = "Last Name can not be null"
            self.form['error'] = True
        else:
            if (DataValidator.isalphacehck(self.form['lastName'])):
                inputError['lastName'] = "Last Name contains only letters"
                self.form['error'] = True

        if (DataValidator.isNull(self.form['email'])):
            inputError['email'] = "Email can not be null"
            self.form['error'] = True
        else:
            if (DataValidator.isemail(self.form['email'])):
                inputError['email'] = "Email must be like student@gmail.com"
                self.form['error'] = True

        if (DataValidator.isNull(self.form['password'])):
            inputError['password'] = "password can not be null"
            self.form['error'] = True

        if (DataValidator.isNull(self.form['address'])):
            inputError['address'] = "Address can not be null"
            self.form['error'] = True

        if (DataValidator.isNull(self.form['gender'])):
            inputError['gender'] = "Gender can not be null"
            self.form['error'] = True

        if (DataValidator.isNull(self.form['dob'])):
            inputError['dob'] = "DOB can not be null"
            self.form['error'] = True
        else:
            if (DataValidator.isDate(self.form['dob'])):
                inputError['dob'] = "Incorrect date format, should be YYYY-MM-DD"
                self.form['error'] = True

        if (DataValidator.isNull(self.form['course_ID'])):
            inputError['course_ID'] = "Course can not be null"
            self.form['error'] = True

        if (DataValidator.isNull(self.form['college_ID'])):
            inputError['college_ID'] = "College can not be null"
            self.form['error'] = True

        if (DataValidator.isNull(self.form['subject_ID'])):
            inputError['subject_ID'] = "Subject can not be null"
            self.form['error'] = True

        return self.form['error']

    def display(self, request, params={}):
        if (params['id'] > 0):
            id = params['id']
            faculty = self.get_service().get(id)
            self.model_to_form(faculty)
        res = render(request, self.get_template(), {
            'form': self.form
            , "preload_data": self.preload(request)
        })
        return res

    def submit(self, request, params={}):
        if (params['id'] > 0):
            pk = params['id']
            duplicate = self.get_service().get_model().objects.exclude(id=pk).filter(email=self.form['email'])
            if duplicate.count() > 0:
                self.form['error'] = True
                self.form['message'] = "Email already exists"
                res = render(request, self.get_template(), {
                    'form': self.form
                    , "preload_data": self.preload(request)
                })
            else:
                faculty = self.form_to_model(Faculty())
                self.get_service().save(faculty)
                self.form['id'] = faculty.id
                self.form['error'] = False
                self.form['message'] = "Faculty updated successfully"
                res = render(request, self.get_template(), {
                    'form': self.form
                             , "preload_data": self.preload(request)
                })
        else:
            duplicate = self.get_service().get_model().objects.filter(email=self.form['email'])
            if (duplicate.count() > 0):
                self.form['error'] = True
                self.form['message'] = "Email already exists"
                res = render(request, self.get_template(), {
                    'form': self.form
                    , "preload_data": self.preload(request)
                })
            else:
                faculty = self.form_to_model(Faculty())
                self.get_service().save(faculty)
                self.form['error'] = False
                self.form['message'] = "Faculty added successfully"
                res = render(request, self.get_template(), {
                    'form': self.form
                             , "preload_data": self.preload(request)
                })
        return res

    def get_template(self):
        return "ors/Faculty.html"

    def get_service(self):
        return FacultyService()