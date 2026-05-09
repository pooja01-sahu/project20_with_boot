from django.shortcuts import render, redirect
from .BaseCtl import BaseCtl
from service.models import Role
from service.service.RoleService import RoleService


class RoleListCtl(BaseCtl):
    count = 1

    def request_to_form(self, requestForm):
        self.form['name'] = requestForm['name']
        self.form['ids'] = requestForm.getlist('ids', None)

    def display(self, request, params={}):
        RoleListCtl.count = self.form['pageNo']
        self.page_list = self.get_service().search(self.form)
        self.form['lastId'] = Role.objects.last().id
        res = render(request, self.get_template(), {"pageList": self.page_list, 'form': self.form})
        return res

    def submit(self, request, params={}):
        self.form['pageNo'] = RoleListCtl.count
        if (request.POST.get("operation") == "next"):
            RoleListCtl.count += 1
            self.form['pageNo'] = RoleListCtl.count
        elif (request.POST.get("operation") == "previous"):
            RoleListCtl.count -= 1
            self.form['pageNo'] = RoleListCtl.count
        elif (request.POST.get("operation") == "new"):
            return redirect("/ORS/Role")
        self.page_list = self.get_service().search(self.form)
        self.form['lastId'] = Role.objects.last().id
        res = render(request, self.get_template(), {"pageList": self.page_list, 'form': self.form})
        return res

    def get_template(self):
        return "ors/RoleList.html"

    def get_service(self):
        return RoleService()