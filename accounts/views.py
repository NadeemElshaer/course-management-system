from django.shortcuts import render, redirect
from django.contrib.auth import login, logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.views import LoginView
from django.contrib import messages
from .forms import RegisterForm
from .models import Student


def register(request):
    """Registers a new user and automatically creates an associated Student profile."""
    if request.method == 'POST':
        form = RegisterForm(request.POST)
        if form.is_valid():
            user = form.save()
            # Registering through this page always creates a Student.
            Student.objects.create(user=user)
            login(request, user)
            messages.success(request, 'Account created successfully! Welcome.')
            return redirect('accounts:profile')
    else:
        form = RegisterForm()
    return render(request, 'accounts/register.html', {'form': form})


class StudentLoginView(LoginView):
    """Standard Login view using the custom login template."""
    template_name = 'accounts/login.html'


def logout_view(request):
    """Logs out the user and redirects to the course list page."""
    logout(request)
    messages.info(request, 'You have been logged out.')
    return redirect('courses:course_list')


@login_required
def profile(request):
    """Displays the student's profile and all courses they are enrolled in."""
    # Creates a Student profile automatically if it doesn't exist yet
    student, created = Student.objects.get_or_create(user=request.user)
    
    enrollments = student.enrollments.select_related('course', 'course__instructor')
    return render(request, 'accounts/profile.html', {
        'student': student,
        'enrollments': enrollments,
    })