
from django.shortcuts import render, redirect, get_object_or_404
from .models import Student, Course
from .forms import StudentForm, CourseForm


# Add Student
def add_student(request):
    if request.method == 'POST':
        form = StudentForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect('add_student')
    else:
        form = StudentForm()

    return render(request, 'students/add_students.html', {
        'form': form
    })


# Dashboard
def dashboard(request):
    total_students = Student.objects.count()
    total_courses = Course.objects.count()

    recent_students = Student.objects.order_by(
        '-created_at'
    )[:5]

    context = {
        'total_students': total_students,
        'total_courses': total_courses,
        'recent_students': recent_students,
    }

    return render(request, 'students/dashboard.html', context)


# Add Course
def add_course(request):
    if request.method == 'POST':
        form = CourseForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect('view_courses')
    else:
        form = CourseForm()

    return render(request, 'students/add_course.html', {
        'form': form
    })


# View Courses
def view_courses(request):
    courses = Course.objects.all().order_by('id')

    return render(request, 'students/view_courses.html', {
        'courses': courses
    })


# Edit Course
def edit_course(request, id):
    course = get_object_or_404(Course, id=id)

    if request.method == 'POST':
        form = CourseForm(request.POST, instance=course)

        if form.is_valid():
            form.save()
            return redirect('view_courses')
    else:
        form = CourseForm(instance=course)

    return render(request, 'students/edit_course.html', {
        'form': form
    })


# Delete Course
def delete_course(request, id):
    course = get_object_or_404(Course, id=id)

    if request.method == 'POST':
        course.delete()
        return redirect('view_courses')

    return render(request, 'students/delete_course.html', {
        'course': course
    })
