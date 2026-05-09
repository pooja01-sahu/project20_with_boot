from service.models import Subject
from service.utility.DataValidator import DataValidator
from .BaseService import BaseService


'''
It contains Subject business logics.
'''
class SubjectService(BaseService):

    def search(self, params):

        q = self.get_model().objects.filter()

        val = params.get("subjectName", None)
        if DataValidator.isNotNull(val):
            q = q.filter(subjectName__icontains=val)

        val = params.get("subjectDescription", None)
        if DataValidator.isNotNull(val):
            q = q.filter(subjectDescription__icontains=val)

        val = params.get("dob", None)
        if DataValidator.isNotNull(val):
            q = q.filter(dob=val)

        val = params.get("course_ID", None)
        if DataValidator.isNotNull(val):
            q = q.filter(course_ID=val)

        val = params.get("courseName", None)
        if DataValidator.isNotNull(val):
            q = q.filter(courseName__icontains=val)

        return q

    def get_model(self):
        return Subject