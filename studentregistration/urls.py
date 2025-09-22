from django.contrib import admin
from django.urls import path
from django.conf import settings
from django.conf.urls.static import static
from authentication import views

urlpatterns = [
    # Admin
    path('admin/', admin.site.urls),

    # Home & Info
    path('', views.show, name="home"),
    path('about/', views.about, name='about'),
    path('contact/', views.contact_view, name="contact"),
    path('html/', views.html_view, name='html'),
    path('css/', views.css_view, name='css'),
    path('js/', views.js_view, name='js'),
    path('nodejs/', views.nodejs_view, name='nodejs'),
    path('java/', views.java_view, name='java'),
    path('react/', views.react, name='react'),
    path('angular/', views.angular, name='angular'),
    path('python/', views.python, name='python'),
     path('flask/', views.flask, name='flask'),
    path('django/', views.django_view, name='django'),
    path('mongodb/', views.mongodb_view, name='mongodb'),
    path('ds/', views.ds, name='ds'),
    path('postgresql/', views.postgresql_view, name='postgresql'),
    path('mysql/', views.mysql_view, name='mysql'),
    path('ml/', views.ml, name='ml'),

    # Authentication
    path("reg_student/", views.reg_student, name="student_register"),
    path("reg_teacher/", views.reg_teacher, name="teacher_register"),

    path("student_login/", views.student_login, name="student_login"),
    path("student_logout/", views.student_logout, name="student_logout"),
    path("teacher_login/", views.teacher_login, name="teacher_login"),

    path("practice/", views.practice, name="practice"),
    path('courses/', views.course_list, name='course_list'),
    path("web/", views.web, name="web"),
    path("machin/", views.machin, name="machin"),
    path("take_quiz/", views.take_quiz, name="take_quiz"), 
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
