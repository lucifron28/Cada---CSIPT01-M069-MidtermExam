from django.shortcuts import render, get_object_or_404
from django.db.models import Sum
from .models import Professor, Course, Assignment

def index(request):
    professors = Professor.objects.all()
    return render(request, 'MidtermCada/index.html', {'professors': professors})

def details(request, professor_id):
    professor = get_object_or_404(Professor, pk=professor_id)
    courses = Course.objects.filter(professor=professor)

    course_data = []
    for course in courses:
        assignments = Assignment.objects.filter(professor=professor, course=course)
        subtotal = assignments.aggregate(subtotal=Sum('total_amount'))['subtotal'] or 0
        course_data.append({
            'course': course,
            'assignments': assignments,
            'subtotal': subtotal,
        })

    grand_total = Assignment.objects.filter(professor=professor).aggregate(
        grand_total=Sum('total_amount')
    )['grand_total'] or 0

    return render(request, 'MidtermCada/details.html', {
        'professor': professor,
        'course_data': course_data,
        'grand_total': grand_total,
    })