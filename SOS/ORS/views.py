from django.shortcuts import render

# Create your views here.
from django.shortcuts import render
from django.http import HttpResponse
from django.views.decorators.csrf import csrf_exempt

# Import controller classes
from ORS.ctl.WelcomeCtl import WelcomeCtl
from ORS.ctl.RoleCtl import RoleCtl
from ORS.ctl.RoleListCtl import RoleListCtl
from ORS.ctl.UserCtl import UserCtl
from ORS.ctl.CollegeCtl import CollegeCtl
from ORS.ctl.CollegeListCtl import CollegeListCtl
from ORS.ctl.CourseCtl import CourseCtl
from ORS.ctl.CourseListCtl import CourseListCtl
from ORS.ctl.FacultyCtl import FacultyCtl
from ORS.ctl.FacultyListCtl import FacultyListCtl
from ORS.ctl.MarksheetCtl import MarksheetCtl
from ORS.ctl.MarksheetListCtl import MarksheetListCtl
from ORS.ctl.StudentCtl import StudentCtl
from ORS.ctl.StudentListCtl import StudentListCtl
from ORS.ctl.SubjectCtl import SubjectCtl
from ORS.ctl.SubjectListCtl import SubjectListCtl
from ORS.ctl.TimeTableCtl import TimeTableCtl
from ORS.ctl.TimeTableListCtl import TimeTableListCtl



def info(request, page, action):
    """Log incoming request details (method, page, action, and path) to stdout."""
    print("REQ Method: ", request.method)
    print("Page: ", page)
    print("Action: ", action)
    print("File Path: ", __file__)
    print("Path: ", request.path)
    print("Full Path: ", request.get_full_path)


@csrf_exempt
def action_id(request, page, action="", id=0):
    """Route a request to the controller matching `page`, passing id=0."""
    print("------------------>1")
    info(request, page, action)
    ctlName = page + "Ctl()"
    ctlObj = eval(ctlName)
    return ctlObj.execute(request, {"id": id, "action": action})


@csrf_exempt
def action(request, page, action=""):
    """Route a request to the controller matching `page`, passing id=0."""
    print("------------------>1")
    info(request, page, action)
    ctlName = page + "Ctl()"
    ctlObj = eval(ctlName)
    return ctlObj.execute(request, {"id": 0, "action": action})


@csrf_exempt
def actionId(request, page, id=0):
    """Route a request to the controller matching `page`, passing the given `id`."""
    print("------------------>", id)
    info(request, page, id)
    ctlName = page + "Ctl()"
    ctlObj = eval(ctlName)
    return ctlObj.execute(request, {"id": id})


@csrf_exempt
def auth_action(request, page):
    """Route an authentication request (login, registration, etc.) to the matching controller."""
    print("Auth Action------------------>", page)
    info(request, page, 0)
    ctlName = page + "Ctl()"
    ctlObj = eval(ctlName)
    return ctlObj.execute(request, {})