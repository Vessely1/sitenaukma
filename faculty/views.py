from django.shortcuts import render, get_object_or_404
from .models import Department, Program, HomePageContent


def home(request):
    homepage_content = HomePageContent.objects.first()
    context = {"homepage_content": homepage_content}
    return render(request, "faculty/home.html", context)


def program_list(request):
    programs = Program.objects.all()
    context = {"programs": programs}
    return render(request, "faculty/program_list.html", context)


def program_detail(request, pk):
    program = get_object_or_404(Program, pk=pk)
    context = {"program": program}
    return render(request, "faculty/program_detail.html", context)


def department_list(request):
    departments = Department.objects.all()
    context = {"departments": departments}
    return render(request, "faculty/department_list.html", context)


def department_detail(request, pk):
    department = get_object_or_404(Department, pk=pk)
    teachers = department.teacher_set.all()
    programs = department.program_set.all()
    context = {"department": department, "teachers": teachers, "programs": programs}
    return render(request, "faculty/department_detail.html", context)
