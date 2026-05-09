from django.shortcuts import render
from ..utility.DataValidator import DataValidator
from .BaseCtl import BaseCtl
from service.models import Subject
from service.service.SubjectService import SubjectService
from service.service.CourseService import CourseService

from ..utility.HtmlUtility import HtmlUtility


class SubjectCtl(BaseCtl):

    # def preload(self, request, params={}):
    #     self.dynamic_preload = CourseService().preload()

    def preload(self, request):

        course_list = CourseService().search({})

        self.preload_data["course_list"] = course_list

        self.preload_data["course_select"] = HtmlUtility.get_list_from_beans(
            "course_ID",
            int(self.form.get("course_ID") or 0),
            course_list,
        )
        return self.preload_data

    def request_to_form(self, requestForm):
        self.form['id'] = requestForm['id']
        self.form['subjectName'] = requestForm['subjectName']
        self.form['subjectDescription'] = requestForm['subjectDescription']
        self.form["course_ID"] = requestForm.get("course_ID", 0)

    def form_to_model(self, obj):
        pk = int(self.form['id'])
        if (pk > 0):
            obj.id = pk
        obj.subjectName = self.form['subjectName']
        obj.subjectDescription = self.form['subjectDescription']
        course_id = int(self.form.get("course_ID") or 0)
        obj.course_ID = course_id
        course = CourseService().get(course_id) if course_id > 0 else None
        obj.courseName = course.name if course else ""
        return obj

    def model_to_form(self, obj):
        if (obj == None):
            return
        self.form['id'] = obj.id
        self.form['subjectName'] = obj.subjectName
        self.form['subjectDescription'] = obj.subjectDescription
        self.form["course_ID"] = int(obj.course_ID) if obj.course_ID else 0

    def input_validation(self):
        super().input_validation()
        inputError = self.form['inputError']

        if (DataValidator.isNull(self.form['subjectName'])):
            inputError['subjectName'] = "Subject Name can not be null"
            self.form['error'] = True
        else:
            if (DataValidator.isalphacehck(self.form['subjectName'])):
                inputError['subjectName'] = "subject Name contains only letters"
                self.form['error'] = True

        if (DataValidator.isNull(self.form['subjectDescription'])):
            inputError['subjectDescription'] = "subject Description  can not be null"
            self.form['error'] = True

        if (DataValidator.isNull(self.form['course_ID'])):
            inputError['course_ID'] = "Course can not be null"
            self.form['error'] = True

        return self.form['error']

    def display(self, request, params={}):
        if (params['id'] > 0):
            id = params['id']
            subject = self.get_service().get(id)
            self.model_to_form(subject)
        res = render(request, self.get_template(), {'form': self.form, "preload_data": self.preload(request)})
        return res

    def submit(self, request, params={}):
        if (params['id'] > 0):
            pk = params['id']
            duplicate = self.get_service().get_model().objects.exclude(id=pk).filter(
                subjectName=self.form['subjectName'])
            if duplicate.count() > 0:
                self.form['error'] = True
                self.form['message'] = "Subject Name already exists"
                res = render(request, self.get_template(), {'form': self.form, "preload_data": self.preload(request)})
            else:
                subject = self.form_to_model(Subject())
                self.get_service().save(subject)
                self.form['id'] = subject.id
                self.form['error'] = False
                self.form['message'] = "Subject updated successfully"
                res = render(request, self.get_template(), {'form': self.form, "preload_data": self.preload(request)})
        else:
            duplicate = self.get_service().get_model().objects.filter(subjectName=self.form['subjectName'])
            if duplicate.count() > 0:
                self.form['error'] = True
                self.form['message'] = "Subject Name already exists"
                res = render(request, self.get_template(), {'form': self.form, "preload_data": self.preload(request)})
            else:
                subject = self.form_to_model(Subject())
                self.get_service().save(subject)
                self.form['error'] = False
                self.form['message'] = "Subject added successfully"
                res = render(request, self.get_template(), {'form': self.form, "preload_data": self.preload(request)})
        return res

    def get_template(self):
        return "ors/Subject.html"

    def get_service(self):
        return SubjectService()
