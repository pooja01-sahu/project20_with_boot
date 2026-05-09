from django.shortcuts import render, redirect
from ..utility.DataValidator import DataValidator
from ..utility.HtmlUtility import HtmlUtility
from django.db.models.manager import BaseManager
from django.http import HttpResponse
from .BaseCtl import BaseCtl
from service.models import User
from service.service.UserService import UserService
from service.service.RoleService import RoleService


class UserCtl(BaseCtl):

    def request_to_form(self, requestForm):
        self.form["id"] = requestForm["id"]
        self.form["firstName"] = requestForm["firstName"]
        self.form["lastName"] = requestForm["lastName"]
        self.form["login"] = requestForm["login"]
        self.form["password"] = requestForm["password"]
        self.form["confirmPassword"] = requestForm["confirmPassword"]
        self.form["dob"] = requestForm["dob"]
        self.form["address"] = requestForm["address"]
        self.form["gender"] = requestForm["gender"]
        self.form["mobileNumber"] = requestForm["mobileNumber"]
        self.form["roleId"] = requestForm["roleId"]
        if self.form['roleId'] != '':
            role = RoleService().get(self.form['roleId'])
            self.form["roleName"] = role.name

    def form_to_model(self, obj):
        role = RoleService().get(self.form['roleId'])
        pk = int(self.form['id'])
        if pk > 0:
            obj.id = pk
        obj.firstName = self.form["firstName"]
        obj.lastName = self.form["lastName"]
        obj.login = self.form["login"]
        obj.password = self.form["password"]
        obj.confirmPassword = self.form["confirmPassword"]
        obj.dob = self.form["dob"]
        obj.address = self.form["address"]
        obj.gender = self.form["gender"]
        obj.mobileNumber = self.form["mobileNumber"]
        obj.role_id = self.form["roleId"]
        obj.role_Name = role.name
        return obj

    def model_to_form(self, obj):
        if (obj == None):
            return
        self.form["id"] = obj.id
        self.form["firstName"] = obj.firstName
        self.form["lastName"] = obj.lastName
        self.form["login"] = obj.login
        self.form["password"] = obj.password
        self.form["confirmPassword"] = obj.confirmPassword
        self.form["dob"] = obj.dob.strftime("%Y-%m-%d")
        self.form["address"] = obj.address
        self.form["gender"] = obj.gender
        self.form["mobileNumber"] = obj.mobileNumber
        self.form["roleId"] = obj.roleId
        self.form["roleName"] = obj.roleName

    def input_validation(self):
        super().input_validation()
        inputError = self.form["inputError"]

        if (DataValidator.isNull(self.form["firstName"])):
            inputError["firstName"] = "First Name is required"
            self.form["error"] = True

        if (DataValidator.isNull(self.form["lastName"])):
            inputError["lastName"] = "Last Name is required"
            self.form["error"] = True

        if (DataValidator.isNull(self.form["login"])):
            inputError["login"] = "Login ID is required"
            self.form["error"] = True
        else:
            if (DataValidator.isemail(self.form['login'])):
                inputError['login'] = "Login ID must be like student@gmail.com"
                self.form['error'] = True

        if (DataValidator.isNull(self.form["password"])):
            inputError["password"] = "Password is required"
            self.form["error"] = True

        if (DataValidator.isNull(self.form["confirmPassword"])):
            inputError["confirmPassword"] = "Confirm Password is required"
            self.form["error"] = True

        if (DataValidator.isNotNull(self.form['confirmPassword'])):
            if (self.form['password'] != self.form['confirmPassword']):
                inputError['confirmPassword'] = "Password & Confirm Password are not same"
                self.form["error"] = True

        if (DataValidator.isNull(self.form["dob"])):
            inputError["dob"] = "DOB is required"
            self.form["error"] = True
        else:
            if (DataValidator.isDate(self.form['dob'])):
                inputError['dob'] = "Incorrect Date of birth"
                self.form['error'] = True

        if (DataValidator.isNull(self.form['gender'])):
            inputError['gender'] = "Gender is required"
            self.form['error'] = True

        if (DataValidator.isNull(self.form["address"])):
            inputError["address"] = "Address is required"
            self.form["error"] = True

        if (DataValidator.isNull(self.form["mobileNumber"])):
            inputError["mobileNumber"] = "Mobile Number is required"
            self.form["error"] = True
        else:
            if (DataValidator.ismobilecheck(self.form['mobileNumber'])):
                inputError['mobileNumber'] = "Mobile No. should start with 6,7,8,9"
                self.form['error'] = True

        if (DataValidator.isNull(self.form['roleId'])):
            inputError['roleId'] = "Role Name is required"
            self.form['error'] = True

        return self.form['error']

    def preload(self, request):
        """Load role list for the role dropdown before rendering the form."""
        role_list = RoleService().search(self.form)
        gender_list = ["Male", "Female"]
        self.preload_data["role_list"] = role_list
        self.preload_data["gender_list"] = gender_list

        self.preload_data["role_select"] = HtmlUtility.get_list_from_beans(
            "roleId",
            int(self.form.get("roleId") or 0),
            self.preload_data["role_list"],
        )
        self.preload_data["gender_select"] = HtmlUtility.get_list_from_list(
            "gender", self.form.get("gender"), self.preload_data["gender_list"]
        )
        print("a-------", self.form.get("gender"))
        return self.preload_data

    # def preload(self, request, params={}):
    #     self.dynamic_preload = RoleService().preload()

    def display(self, request, params={}):
        if (params['id'] > 0):
            user = self.get_service().get(params['id'])
            self.model_to_form(user)
        res = render(request, self.get_template(), {'form': self.form, "preload_data": self.preload(request)})
        return res

    def submit(self, request, params={}):
        if (int(self.form['id']) > 0):
            pk = int(self.form['id'])
            duplicate = self.get_service().get_model().objects.exclude(id=pk).filter(login=self.form['login'])
            if duplicate.count() > 0:
                self.form['error'] = True
                self.form['message'] = "Login Id already exist"
                res = render(request, self.get_template(), {'form': self.form, "preload_data": self.preload(request)})
            else:
                user = self.form_to_model(User())
                self.get_service().save(user)
                self.form['id'] = user.id
                self.form['error'] = False
                self.form['message'] = "User updated successfully"
                res = render(request, self.get_template(), {'form': self.form, "preload_data": self.preload(request)})
        else:
            duplicate = self.get_service().get_model().objects.filter(login=self.form['login'])
            if duplicate.count() > 0:
                self.form['error'] = True
                self.form['message'] = "Login Id already exist"
                res = render(request, self.get_template(), {'form': self.form, "preload_data": self.preload(request)})
            else:
                user = self.form_to_model(User())
                self.get_service().save(user)
                self.form['error'] = False
                self.form['message'] = "User added successfully"
                res = render(request, self.get_template(), {'form': self.form, "preload_data": self.preload(request)})
        return res

    def get_template(self):
        return "ors/User.html"

    def get_service(self):
        return UserService()
