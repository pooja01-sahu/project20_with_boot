from service.models import Role
from service.utility.DataValidator import DataValidator
from .BaseService import BaseService
from django.db.models import Max

'''
It contains Role business logics.   
'''


class RoleService(BaseService):

    def search(self, params):
        pageNo = int(params.get("pageNo", 1))

        q = self.get_model().objects.filter()

        val = params.get("name", None)
        if DataValidator.isNotNull(val):
            q = q.filter(name=val)

        val = params.get("description", None)
        if DataValidator.isNotNull(val):
            q = q.filter(description=val)

        start = int((pageNo - 1) * self.pageSize)
        end = start + self.pageSize

        q = q[start:end]

        params["maxId"] = q.aggregate(Max("id"))["id__max"] or 0
        params["index"] = start

        return q

    def get_model(self):
        return Role
