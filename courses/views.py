from django.shortcuts import render, get_object_or_404
from .models import Course, Instructor, Category


def course_list(request):
    """Lists all courses. Also supports optional category filtering (?category=<id>)."""
    courses = Course.objects.select_related('instructor', 'category').all()

    category_id = request.GET.get('category')
    selected_category = None
    if category_id:
        selected_category = get_object_or_404(Category, pk=category_id)
        courses = courses.filter(category=selected_category)

    context = {
        'courses': courses,
        'categories': Category.objects.all(),
        'selected_category': selected_category,
        'instructors': Instructor.objects.all(),
    }
    return render(request, 'courses/course_list.html', context)


def course_detail(request, pk):
    """Shows a single course, its instructor, and its enrolled students."""
    course = get_object_or_404(
        Course.objects.select_related('instructor', 'category'), pk=pk
    )
    enrollments = course.enrollments.select_related('student__user')

    user_enrollment = None
    if request.user.is_authenticated and hasattr(request.user, 'student'):
        user_enrollment = course.enrollments.filter(student=request.user.student).first()

    context = {
        'course': course,
        'enrollments': enrollments,
        'user_enrollment': user_enrollment,
    }
    return render(request, 'courses/course_detail.html', context)


def course_search(request):
    """Search courses by title using ?q=."""
    query = request.GET.get('q', '').strip()
    courses = Course.objects.select_related('instructor').filter(
        title__icontains=query
    ) if query else Course.objects.none()

    context = {
        'courses': courses,
        'query': query,
        'search_mode': True,
        'categories': Category.objects.all(),
        'instructors': Instructor.objects.all(),
    }
    return render(request, 'courses/course_list.html', context)


def course_by_instructor(request, instructor_id):
    """Filter courses by a specific instructor, and show the instructor's page."""
    instructor = get_object_or_404(Instructor, pk=instructor_id)
    courses = instructor.courses.select_related('category').all()

    context = {
        'instructor': instructor,
        'courses': courses,
    }
    return render(request, 'courses/instructor_detail.html', context)
