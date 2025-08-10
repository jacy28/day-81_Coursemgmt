from django.shortcuts import render
from .models import Course, Teacher, Lesson

def course_home(request):
    courses = Course.objects.all()
    teachers = Teacher.objects.all()
    lessons = Lesson.objects.all()
    return render(request, 'courses/home.html', {
        'courses': courses,
        'teachers': teachers,
        'lessons': lessons,
    })
