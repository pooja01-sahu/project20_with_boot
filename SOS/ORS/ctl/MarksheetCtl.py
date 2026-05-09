from .BaseCtl import BaseCtl
from django.shortcuts import render
from ..utility.DataValidator import DataValidator
from service.models import Marksheet
from service.service.MarksheetService import MarksheetService

from ..utility.HtmlUtility import HtmlUtility
from service.service.StudentService import StudentService


class MarksheetCtl(BaseCtl):

    def preload(self, request):
        """Load student list for the student dropdown before rendering the form."""
        student_list = StudentService().search(self.form)
        self.preload_data["student_list"] = student_list
        self.preload_data["student_select"] = HtmlUtility.get_list_from_beans(
            "student_id",
            int(self.form.get("student_id") or 0),
            self.preload_data["student_list"],
        )
        return self.preload_data

    def request_to_form(self, requestForm):
        self.form['id'] = requestForm['id']
        self.form['name'] = requestForm['name']
        self.form['rollNumber'] = requestForm['rollNumber']
        self.form['physics'] = requestForm['physics']
        self.form['chemistry'] = requestForm['chemistry']
        self.form['maths'] = requestForm['maths']
        self.form["year"] = requestForm.get("year", "")
        self.form["student_id"] = requestForm.get("student_id", 0)

    def form_to_model(self, obj):
        pk = int(self.form['id'])
        if pk > 0:
            obj.id = pk
        obj.rollNumber = self.form['rollNumber']
        obj.name = self.form['name']
        obj.physics = self.form['physics']
        obj.chemistry = self.form['chemistry']
        obj.maths = self.form['maths']
        obj.year = int(self.form.get("year") or 0)
        obj.student_id = self.form.get("student_id", 0)
        return obj

    def model_to_form(self, obj):
        if obj == None:
            return
        self.form['id'] = obj.id
        self.form['name'] = obj.name
        self.form['rollNumber'] = obj.rollNumber
        self.form['physics'] = obj.physics
        self.form['chemistry'] = obj.chemistry
        self.form['maths'] = obj.maths
        self.form["year"] = obj.year
        self.form["student_id"] = int(obj.student_id) if obj.student_id else 0
        self.form["total"] = obj.total
        self.form["percentage"] = obj.percentage

    def input_validation(self):
        super().input_validation()
        inputError = self.form['inputError']

        if (DataValidator.isNull(self.form['rollNumber'])):
            inputError['rollNumber'] = "Roll Number can not be null"
            self.form['error'] = True
        else:
            if (DataValidator.ischeckroll(self.form['rollNumber'])):
                inputError['rollNumber'] = "Roll Number must be alpha numeric"
                self.form['error'] = True

        if (DataValidator.isNull(self.form['name'])):
            inputError['name'] = "Name can not be null"
            self.form['error'] = True
        else:
            if (DataValidator.isalphacehck(self.form['name'])):
                inputError['name'] = "Name contains only letters"
                self.form['error'] = True

        if (DataValidator.isNull(self.form['physics'])):
            inputError['physics'] = "Physics can not be null"
            self.form['error'] = True
        else:
            if (DataValidator.ischeck(self.form['physics'])):
                inputError['physics'] = "Please Enter Number below 100"
                self.form['error'] = True

        if (DataValidator.isNull(self.form['chemistry'])):
            inputError['chemistry'] = "Chemistry can not be null"
            self.form['error'] = True
        else:
            if (DataValidator.ischeck(self.form['chemistry'])):
                inputError['chemistry'] = "Please Enter Number below 100"
                self.form['error'] = True

        if (DataValidator.isNull(self.form['maths'])):
            inputError['maths'] = "Maths can not be null"
            self.form['error'] = True
        else:
            if (DataValidator.ischeck(self.form['maths'])):
                inputError['maths'] = "Please Enter Number below 100"
                self.form['error'] = True
        if DataValidator.isNull(self.form.get("year")):
            inputError["year"] = "Year can not be null"
            self.form["error"] = True
        elif not DataValidator.isInteger(self.form.get("year")):
            inputError["year"] = "Year must be an integer"
            self.form["error"] = True

        if DataValidator.isNull(self.form.get("student_id")):
            inputError["student_id"] = "Student can not be null"
            self.form["error"] = True

        return self.form['error']

    def display(self, request, params={}):
        if (params['id'] > 0):
            marksheet = self.get_service().get(params['id'])
            self.model_to_form(marksheet)
        res = render(request, self.get_template(), {'form': self.form, "preload_data": self.preload(request)})
        return res

    def submit(self, request, params={}):
        if (params['id'] > 0):
            pk = params['id']
            duplicate = self.get_service().get_model().objects.exclude(id=pk).filter(rollNumber=self.form['rollNumber'])
            if duplicate.count() > 0:
                self.form['error'] = True
                self.form['message'] = "Roll Number already exists"
                res = render(request, self.get_template(), {'form': self.form, "preload_data": self.preload(request)})
                return res
            else:
                marksheet = self.form_to_model(Marksheet())
                self.get_service().save(marksheet)
                self.form['id'] = marksheet.id
                self.form['error'] = False
                self.form['message'] = "Marksheet updated successfully"
                res = render(request, self.get_template(), {'form': self.form, "preload_data": self.preload(request)})
                return res
        else:
            duplicate = self.get_service().get_model().objects.filter(rollNumber=self.form['rollNumber'])
            if duplicate.count() > 0:
                self.form['error'] = True
                self.form['message'] = "Roll Number already exists"
                res = render(request, self.get_template(), {'form': self.form , "preload_data": self.preload(request)})
                return res
            else:
                marksheet = self.form_to_model(Marksheet())
                self.get_service().save(marksheet)
                self.form['error'] = False
                self.form['message'] = "Marksheet added successfully"
                res = render(request, self.get_template(), {'form': self.form , "preload_data": self.preload(request)})
                return res

    def get_template(self):
        return "ors/Marksheet.html"

    def get_service(self):
        return MarksheetService()