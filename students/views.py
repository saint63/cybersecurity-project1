from django.shortcuts import render, get_object_or_404
from django.http import HttpResponse, Http404
from .models import Student
from django.contrib.auth.decorators import login_required
from django.db import connection
import logging

logger = logging.getLogger('students.security')

@login_required
def home(request):
    student = Student.objects.get(user=request.user)
    return render(request, 'dashboard.html', {'student': student})

@login_required
def student_detail(request, student_id):
    # student = Student.objects.get(id=student_id)
    
    try:
        # A01 - Broken Access Control Fix  
        student = get_object_or_404(Student, id=student_id, user=request.user)
    except Http404:
        # A09 - Security Logging and Monitoring Failures Fix        
        logger.warning("Student record access denied or unavailable: user=%s resource=%s", request.user.id, student_id)
        raise
    return render(request, 'dashboard.html', {'student': student})

@login_required
def search(request):
    query = request.GET.get('q', '')

    with connection.cursor() as cursor:
        #sql = f"SELECT * FROM students_student WHERE name = '{query}'"
        #cursor.execute(sql)

        #sql = "SELECT * FROM students_student WHERE name = %s"
        #cursor.execute(sql, [query])
        # A03 - SQL Injection Fix
        sql = "SELECT * FROM students_student WHERE name = %s AND user_id = %s"
        cursor.execute(sql, [query, request.user.id])
        results = cursor.fetchall()

    return HttpResponse(str(results))