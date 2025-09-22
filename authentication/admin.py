from django.contrib import admin
from .models import User, Student, Contact, Course, QuizQuestion
# User Admin
class UserAdmin(admin.ModelAdmin):
    list_display = ('id','full_name','email','phone','is_teacher','is_student')
    search_fields = ('full_name','email','phone')
    list_filter = ('is_teacher','is_student')

# Student Admin
class StudentAdmin(admin.ModelAdmin):
    list_display = ("id", "name", "email", "phone", "course")
    search_fields = ("name", "email", "phone")
    list_filter = ("course",)

# Contact Admin
class ContactAdmin(admin.ModelAdmin):
    list_display = ("name", "email", "subject", "created_at")
    search_fields = ("name", "email", "subject")
    list_filter = ("created_at",)

# Course Admin
class CourseAdmin(admin.ModelAdmin):
    list_display = ('title', 'duration', 'level')  
    search_fields = ('title', 'level')             

# QUIZ Admin
class QuizQuestionAdmin(admin.ModelAdmin):
    list_display = ("question", "level", "correct_answer")
    list_filter = ("level",)
    search_fields = ("question",)

# Register models (no duplicates)
admin.site.register(User, UserAdmin)
admin.site.register(Student, StudentAdmin)
admin.site.register(Contact, ContactAdmin)
admin.site.register(Course, CourseAdmin)
admin.site.register(QuizQuestion, QuizQuestionAdmin)
