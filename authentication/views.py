from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.contrib.auth import authenticate, login, logout
from django.conf import settings
from django.core.mail import send_mail
from .forms import TeacherRegistrationForm, ContactForm, TeacherLoginForm, DynamicQuizForm
from .models import Student, Course, QuizQuestion
from django.urls import reverse
from django.db.models import Prefetch
from django.contrib.auth import get_user_model
import random
# ------------------------------
# Basic Views
# ------------------------------
def show(request):
    return render(request, "home.html")

def about(request):
    return render(request, "about.html")

def django_view(request):
    return render(request, "django.html")

def react(request):
    return render(request, "react.html")

def html_view(request):
    return render(request, "html.html")

def css_view(request):
    return render(request, "css.html")

def js_view(request):
    return render(request, "js.html")

def nodejs_view(request):
    return render(request, "nodejs.html")

def angular(request):
    return render(request, "angular.html")

def flask(request):
    return render(request, 'flask.html') 

def ds(request):
    return render(request, "ds.html")

def ml(request):
    return render(request, "ml.html")

def python(request):
    return render(request, "python.html")


def java_view(request):
    return render(request, "java.html")

def mysql_view(request):
    return render(request, 'mysql.html')

def mongodb_view(request):
    return render(request, 'mongodb.html')

def postgresql_view(request):
    return render(request, 'postgresql.html')

# ------------------------------
# Contact View
# ------------------------------
def contact_view(request):
    if request.method == "POST":
        form = ContactForm(request.POST)
        if form.is_valid():
            form.save()
            try:
                send_mail(
                    subject=f"New Contact: {form.cleaned_data['subject']}",
                    message=f"Name: {form.cleaned_data['name']}\nEmail: {form.cleaned_data['email']}\n\nMessage:\n{form.cleaned_data['message']}",
                    from_email=settings.EMAIL_HOST_USER,
                    recipient_list=[settings.EMAIL_HOST_USER],
                    fail_silently=False,
                )
            except Exception as e:
                messages.warning(request, f"Message saved but email failed: {e}")
            messages.success(request, "Your message has been sent!")
            return redirect('contact')
        messages.error(request, "Please correct the errors below.")
    else:
        form = ContactForm()
    return render(request, "contactus.html")

# ================== STUDENT CRUD ==================

def reg_student(request):
    if request.method == "POST":
        student = Student.objects.create(
            name=request.POST.get('s_name'),
            father_name=request.POST.get('s_fathername'),
            mother_name=request.POST.get('s_mothername'),
            address=request.POST.get('s_addr'),
            school=request.POST.get('s_school'),
            contact_number=request.POST.get('s_contactnumber'),
            email=request.POST.get('s_email'),
            gender=request.POST.get('s_gender'),
            student_class=request.POST.get('s_class'),
        )
        return redirect("success_page")  # apna page dal do
    return render(request, "student_REG.html")

def student_login(request):
    if request.method == "POST":
        email = request.POST.get("s_email")
        password = request.POST.get("s_password")

        # Django authenticate
        user = authenticate(request, username=email, password=password)

        if user is not None and user.is_student:
            login(request, user)
            messages.success(request, "Welcome back! You have logged in successfully.")
            return redirect("student_dashboard")  # change this to your student dashboard url name
        else:
            messages.error(request, "Invalid credentials or you are not registered as student.")
            return redirect("student_login")

    return render(request, "student_login.html")

def student_logout(request):
    logout(request)
    messages.info(request, "You have been logged out.")
    return redirect("student_login")

def success_page(request):
    return render(request, "success.html")

# ================== TEACHER CRUD ==================

def reg_teacher(request):
    if request.method == "POST":
        form = TeacherRegistrationForm(request.POST)
        if form.is_valid():
            user = form.save(commit=False)
            user.is_teacher = True
            user.save()
            messages.success(request, "Teacher registered successfully!")
            return redirect("home")  # ya jo bhi page open karna hai
    else:
        form = TeacherRegistrationForm()
    return render(request, "teacher_reg.html")

def teacher_login(request):
    if request.method == "POST":
        form = TeacherLoginForm(request.POST)
        if form.is_valid():
            email = form.cleaned_data.get("t_email")
            password = form.cleaned_data.get("t_password")

            user = authenticate(request, email=email, password=password)
            if user is not None and user.is_teacher:  # केवल teacher को login होने देंगे
                login(request, user)
                messages.success(request, "Welcome, you have logged in successfully!")
                return redirect("teacher_dashboard")  # अपने teacher dashboard का url name use करो
            else:
                messages.error(request, "Invalid email or password, or not authorized as Teacher.")
                return redirect("teacher_login")
    else:
        form = TeacherLoginForm()
    
    return render(request, "teacher_login.html", {"form": form})

def practice(request):
    # problems list: id, title, description, starter_code, expected_output (string)
    problems = [
        {
            'id': 1,
            'title': 'Hello World',
            'description': 'Print "Hello, World!"',
            'starter_code': 'print("Hello, World!")',
            'expected_output': 'Hello, World!\n'
        },
        {
            'id': 2,
            'title': 'Sum of two numbers',
            'description': 'Read two integers from input() (space separated) and print their sum.',
            'starter_code': 'a,b = map(int, input().split())\nprint(a+b)',
            'expected_output': '7\n'  # example expected output for input "3 4"
        },
        {
            'id': 3,
            'title': 'Factorial (small n)',
            'description': 'Read n from input() and print factorial(n) (n <= 10).',
            'starter_code': 'n = int(input())\nres = 1\nfor i in range(1, n+1):\n    res *= i\nprint(res)',
            'expected_output': '120\n'  # example for input "5"
        }
    ]
    return render(request, 'practice.html')


def course_list(request):
    courses = Course.objects.all()
    return render(request, 'courses.html', {'courses': courses})

def web(request):
    courses = (
        Course.objects
        .prefetch_related("modules", "timeline")
        .order_by("id")
    )
    context = {
        "courses": courses,
        "page_title": "Web Development Courses",
    }

    return render(request, "web.html", context)

def machin(request):
    courses = (
        Course.objects
        .prefetch_related("modules", "timeline")
        .order_by("id")
    )
    context = {
        "courses": courses,
        "page_title": "Machine Learning Course",
    }

    return render(request, "machin.html", context)

def take_quiz(request):
    if request.method == "POST":
        score = 0
        total = 0
        for key, value in request.POST.items():
            if key.startswith("q"):   # question ke liye
                qid = key.split("_")[1]
                try:
                    question = QuizQuestion.objects.get(id=qid)
                    if question.correct_answer == value:
                        score += 1
                except QuizQuestion.DoesNotExist:
                    pass
                total += 1
        return render(request, "quiz_result.html", {"score": score, "total": total})

    # By default Easy level questions load karo
    questions = QuizQuestion.objects.filter(level="easy")
    return render(request, "take_quiz.html", {"questions": questions})