from django.shortcuts import render
from ..utility.DataValidator import DataValidator
from .BaseCtl import BaseCtl
from service.models import TimeTable
from service.service.CourseService import CourseService
from service.service.SubjectService import SubjectService
from service.service.TimeTableService import TimeTableService
from ..utility.HtmlUtility import HtmlUtility


class TimeTableCtl(BaseCtl):
    # def preload(self, request, params={}):
    #     self.course_List = CourseService().preload()
    #     self.subject_List = SubjectService().preload()

    def preload(self, request):
        course_list = CourseService().search({})
        subject_list = SubjectService().search({})

        self.preload_data["course_list"] = course_list
        self.preload_data["subject_list"] = subject_list

        self.preload_data["course_select"] = HtmlUtility.get_list_from_beans(
            "course_ID",
            int(self.form.get("course_ID") or 0),
            course_list,
        )

        self.preload_data["subject_select"] = HtmlUtility.get_list_from_beans(
            "subject_ID",
            int(self.form.get("subject_ID") or 0),
            subject_list,
        )
        return self.preload_data

    def request_to_form(self, requestForm):
        self.form['id'] = requestForm['id']
        self.form['examTime'] = requestForm['examTime']
        self.form['examDate'] = requestForm['examDate']
        self.form["course_ID"] = requestForm.get("course_ID", 0)
        self.form["subject_ID"] = requestForm.get("subject_ID", 0)
        self.form['semester'] = requestForm['semester']

    def model_to_form(self, obj):
        if (obj == None):
            return
        self.form['id'] = obj.id
        self.form['examTime'] = obj.examTime
        self.form['examDate'] = obj.examDate.strftime("%Y-%m-%d")
        self.form["course_ID"] = int(obj.course_ID) if obj.course_ID else 0
        self.form["subject_ID"] = int(obj.subject_ID) if obj.subject_ID else 0
        self.form['semester'] = obj.semester

    def form_to_model(self, obj):
        course = CourseService().get(self.form['courseId'])
        subject = SubjectService().get(self.form['subjectId'])
        pk = int(self.form['id'])
        if (pk > 0):
            obj.id = pk
        obj.examTime = self.form['examTime']
        obj.examDate = self.form['examDate']
        course_id = int(self.form.get("course_ID") or 0)
        obj.course_ID = course_id
        course = CourseService().get(course_id) if course_id > 0 else None
        obj.courseName = course.name if course else ""

        subject_id = int(self.form.get("subject_ID") or 0)
        obj.subject_ID = subject_id
        subject = SubjectService().get(subject_id) if subject_id > 0 else None
        obj.subjectName = subject.subjectName if subject else ""
        obj.semester = self.form['semester']
        return obj

    # Validate Form
    def input_validation(self):
        super().input_validation()
        inputError = self.form['inputError']

        if (DataValidator.isNull(self.form['examTime'])):
            inputError['examTime'] = "Exam Time can not be null"
            self.form['error'] = True

        if (DataValidator.isNull(self.form['examDate'])):
            inputError['examDate'] = "Exam Date can not be null"
            self.form['error'] = True

        if (DataValidator.isNotNull(self.form['examDate'])):
            if (DataValidator.isDate(self.form['examDate'])):
                inputError['examDate'] = "Incorrect date format, should be YYYY-MM-DD"
                self.form['error'] = True

        if (DataValidator.isNull(self.form['course_ID'])):
            inputError['course_ID'] = "Course can not be null"
            self.form['error'] = True

        if (DataValidator.isNull(self.form['subject_ID'])):
            inputError['subject_ID'] = "Subject can not be null"
            self.form['error'] = True

        if (DataValidator.isNull(self.form['semester'])):
            inputError['semester'] = "Semester can not be null"
            self.form['error'] = True
        return self.form['error']

    def display(self, request, params={}):
        if (params['id'] > 0):
            r = self.get_service().get(params['id'])
            self.model_to_form(r)
        res = render(request, self.get_template(), {
            'form': self.form
            , "preload_data": self.preload(request)
        })
        return res

    def submit(self, request, params={}):
        if (params['id'] > 0):
            pk = params['id']
            duplicate = TimeTable.objects.exclude(id=pk).filter(
                subject_ID=self.form['subject_ID'],
                examTime=self.form['examTime'],
                examDate=self.form['examDate']
            )
            if duplicate.count() > 0:
                self.form['error'] = True
                self.form['message'] = "Exam Time, Exam Date, Subject name already exists"
                return render(request, self.get_template(), {
                    'form': self.form
                    , "preload_data": self.preload(request)
                })
            else:
                timeTable = self.form_to_model(TimeTable())
                self.get_service().save(timeTable)
                self.form['id'] = timeTable.id
                self.form['error'] = False
                self.form['message'] = "Timetable updated successfully"
                return render(request, self.get_template(), {
                    'form': self.form
                    , "preload_data": self.preload(request)
                })
        else:
            duplicate = TimeTable.objects.filter(
                subject_ID=self.form['subject_ID'],
                examTime=self.form['examTime'],
                examDate=self.form['examDate']
            )
            if duplicate.count() > 0:
                self.form['error'] = True
                self.form['message'] = "Exam Time, Exam Date, Subject name already exists"
                return render(request, self.get_template(), {
                    'form': self.form
                    , "preload_data": self.preload(request)
                })
            else:
                timeTable = self.form_to_model(TimeTable())
                self.get_service().save(timeTable)
                self.form['error'] = False
                self.form['message'] = "Timetable added successfully"
                return render(request, self.get_template(), {
                    'form': self.form
                    , "preload_data": self.preload(request)
                })

    def get_template(self):
        return "ors/TimeTable.html"

    def get_service(self):
        return TimeTableService()
