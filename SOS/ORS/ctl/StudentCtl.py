from service.service.CollegeService import CollegeService
from .BaseCtl import BaseCtl
from django.shortcuts import render
from ..utility.DataValidator import DataValidator
from service.models import Student
from service.service.StudentService import StudentService
from ..utility.HtmlUtility import HtmlUtility


class StudentCtl(BaseCtl):

    # def preload(self, request, params={}):
    #     self.dynamic_preload = CollegeService().preload()

    def preload(self, request):
        """Load college list for the college dropdown before rendering the form."""
        college_list = CollegeService().search({})

        self.preload_data["college_list"] = college_list

        self.preload_data["college_select"] = HtmlUtility.get_list_from_beans(
            "college_ID",
            int(self.form.get("college_ID") or 0),
            self.preload_data["college_list"],
        )

        return self.preload_data

    def get_college_name(self, college_id):
        """Return the college name for the selected college id."""
        if DataValidator.isNull(college_id):
            return ""
        college = CollegeService().get(college_id)
        if college is None:
            return ""
        return college.name

    def request_to_form(self, requestForm):
        self.form['id'] = requestForm['id']
        self.form['firstName'] = requestForm['firstName']
        self.form['lastName'] = requestForm['lastName']
        self.form['dob'] = requestForm['dob']
        self.form['mobileNumber'] = requestForm['mobileNumber']
        self.form['email'] = requestForm['email']
        self.form["college_ID"] = requestForm.get("college_ID", 0)
        self.form["collegeName"] = requestForm.get("collegeName", "")

        # if self.form['collegeId'] != '':
        #     college = CollegeService().get(self.form['collegeId'])
        #     self.form["collegeName"] = college.name

    def form_to_model(self, obj):
        pk = int(self.form['id'])
        if (pk > 0):
            obj.id = pk
        obj.firstName = self.form['firstName']
        obj.lastName = self.form['lastName']
        obj.dob = self.form['dob']
        obj.mobileNumber = self.form['mobileNumber']
        obj.email = self.form['email']
        obj.college_ID = self.form.get("college_ID", 0)
        obj.collegeName = self.get_college_name(obj.college_ID)
        return obj

    def model_to_form(self, obj):
        if (obj == None):
            return
        self.form['id'] = obj.id
        self.form['firstName'] = obj.firstName
        self.form['lastName'] = obj.lastName
        self.form['dob'] = obj.dob.strftime("%Y-%m-%d")
        self.form['mobileNumber'] = obj.mobileNumber
        self.form['email'] = obj.email
        self.form["college_ID"] = int(obj.college_ID) if obj.college_ID else 0
        self.form["collegeName"] = obj.collegeName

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

        if (DataValidator.isNull(self.form['dob'])):
            inputError['dob'] = "DOB can not be null"
            self.form['error'] = True
        else:
            if (DataValidator.isDate(self.form['dob'])):
                inputError['dob'] = "Incorrect Date, should be YYYY-MM-DD"
                self.form['error'] = True

        if (DataValidator.isNull(self.form['mobileNumber'])):
            inputError['mobileNumber'] = "Mobile Number can not be null"
            self.form['error'] = True
        else:
            if (DataValidator.ismobilecheck(self.form['mobileNumber'])):
                inputError['mobileNumber'] = "Mobile Number must start with 6,7,8,9"
                self.form['error'] = True

        if (DataValidator.isNull(self.form['email'])):
            inputError['email'] = "Email can not be null"
            self.form['error'] = True
        else:
            if (DataValidator.isemail(self.form['email'])):
                inputError['email'] = "Email Id must be like student@gmail.com"
                self.form['error'] = True

        if DataValidator.isNull(self.form.get("college_ID")):
            inputError["college_ID"] = "College can not be null"
            self.form["error"] = True

        return self.form['error']

    def display(self, request, params={}):
        if (params['id'] > 0):
            student = self.get_service().get(params['id'])
            self.model_to_form(student)
        res = render(request, self.get_template(), {'form': self.form, "preload_data": self.preload(request)})
        return res

    def submit(self, request, params={}):
        if (params['id'] > 0):
            pk = params['id']
            duplicate = self.get_service().get_model().objects.exclude(id=pk).filter(email=self.form['email'])
            if duplicate.count() > 0:
                self.form['error'] = True
                self.form['message'] = "Email already exists"
                res = render(request, self.get_template(), {'form': self.form, "preload_data": self.preload(request)})
            else:
                student = self.form_to_model(Student())
                self.get_service().save(student)
                self.form['id'] = student.id
                self.form['error'] = False
                self.form['message'] = "Student updated successfully"
                res = render(request, self.get_template(), {'form': self.form, "preload_data": self.preload(request)})
        else:
            duplicate = self.get_service().get_model().objects.filter(email=self.form['email'])
            if duplicate.count() > 0:
                self.form['error'] = True
                self.form['message'] = "Email already exists"
                res = render(request, self.get_template(), {'form': self.form, "preload_data": self.preload(request)})
            else:
                student = self.form_to_model(Student())
                self.get_service().save(student)
                self.form['error'] = False
                self.form['message'] = "Student added successfully"
                res = render(request, self.get_template(), {'form': self.form, "preload_data": self.preload(request)})
        return res

    def get_template(self):
        return "ors/Student.html"

    def get_service(self):
        return StudentService()
