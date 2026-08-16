from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import Enrollment
from .forms import EnrollmentForm
from courses.models import Course


@login_required
def enroll_course(request, course_id):
    """Lets a logged-in student enroll in a course."""
    course = get_object_or_404(Course, pk=course_id)
    student = request.user.student

    already_enrolled = Enrollment.objects.filter(student=student, course=course).exists()

    if request.method == 'POST':
        if already_enrolled:
            messages.warning(request, 'You are already enrolled in this course.')
        else:
            Enrollment.objects.create(student=student, course=course)
            messages.success(request, f'Successfully enrolled in "{course.title}".')
        return redirect('courses:course_detail', pk=course.pk)

    return render(request, 'enrollments/enroll.html', {
        'course': course,
        'already_enrolled': already_enrolled,
    })


@login_required
def edit_enrollment(request, pk):
    """Lets a student edit (change the course of) or cancel their own enrollment."""
    enrollment = get_object_or_404(Enrollment, pk=pk, student=request.user.student)

    if request.method == 'POST':
        if 'cancel' in request.POST:
            course_title = enrollment.course.title
            enrollment.delete()
            messages.success(request, f'Successfully cancelled enrollment in "{course_title}".')
            return redirect('accounts:profile')

        form = EnrollmentForm(request.POST, instance=enrollment)
        if form.is_valid():
            form.save()
            messages.success(request, 'Enrollment updated successfully.')
            return redirect('accounts:profile')
    else:
        form = EnrollmentForm(instance=enrollment)

    return render(request, 'enrollments/edit_enrollment.html', {
        'form': form,
        'enrollment': enrollment,
    })