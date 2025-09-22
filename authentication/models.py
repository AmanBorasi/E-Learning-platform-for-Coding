from django.db import models
from django.contrib.auth.models import AbstractBaseUser, BaseUserManager
from django.conf import settings

# ------------------------------
# Custom User Manager
# ------------------------------
class UserManager(BaseUserManager):
    def create_user(self, email, full_name, password=None, is_teacher=False, is_student=False):
        if not email:
            raise ValueError('Users must have an email address')
        user = self.model(
            email=self.normalize_email(email),
            full_name=full_name,
            is_teacher=is_teacher,
            is_student=is_student
        )
        user.set_password(password)
        user.save(using=self._db)
        return user

    def create_superuser(self, email, full_name, password):
        user = self.create_user(email, full_name, password)
        user.is_admin = True
        user.save(using=self._db)
        return user

# ------------------------------
# Custom User Model
# ------------------------------
class User(AbstractBaseUser):
    full_name = models.CharField(max_length=255)
    email = models.EmailField(unique=True)
    phone = models.CharField(max_length=20, blank=True, null=True)

    # Roles
    is_teacher = models.BooleanField(default=False)
    is_student = models.BooleanField(default=False)

    # Additional Fields
    subject = models.CharField(max_length=255, blank=True, null=True)
    experience = models.PositiveIntegerField(blank=True, null=True)
    course = models.CharField(max_length=255, blank=True, null=True)
    age = models.PositiveIntegerField(blank=True, null=True)

    is_active = models.BooleanField(default=True)
    is_admin = models.BooleanField(default=False)

    objects = UserManager()

    USERNAME_FIELD = 'email'
    REQUIRED_FIELDS = ['full_name']

    def __str__(self):
        return self.email

    def has_perm(self, perm, obj=None):
        return True

    def has_module_perms(self, app_label):
        return True

    @property
    def is_staff(self):
        return self.is_admin

# ------------------------------
# Student Model
# ------------------------------
class Student(models.Model):
    name = models.CharField(max_length=100)
    father_name = models.CharField(max_length=100)
    mother_name = models.CharField(max_length=100)
    address = models.TextField()
    school = models.CharField(max_length=200)
    contact_number = models.CharField(max_length=15)
    email = models.EmailField(unique=True)
    gender = models.CharField(max_length=10)
    student_class = models.CharField(max_length=50)
    phone = models.CharField(max_length=15, null=True, blank=True)
    course = models.CharField(max_length=100, null=True, blank=True)

    def __str__(self):
        return self.name

# ------------------------------
# Contact Model
# ------------------------------
class Contact(models.Model):
    name = models.CharField(max_length=255)
    email = models.EmailField()
    subject = models.CharField(max_length=255)
    message = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.name} - {self.email}"

# ------------------------------
# Course Model
# ------------------------------
class Course(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField()
    duration = models.CharField(max_length=100)  # e.g. "3 Months"
    level = models.CharField(
        max_length=50, 
        choices=[
            ('Beginner','Beginner'),
            ('Intermediate','Intermediate'),
            ('Advanced','Advanced')
        ]
    )

    def __str__(self):
        return self.title
    
class QuizQuestion(models.Model):
    LEVEL_CHOICES = [
        ('easy', 'Easy'),
        ('medium', 'Medium'),
        ('hard', 'Hard'),
    ]

    question = models.CharField(max_length=255)
    option1 = models.CharField(max_length=100)
    option2 = models.CharField(max_length=100)
    option3 = models.CharField(max_length=100)
    option4 = models.CharField(max_length=100)
    correct_answer = models.CharField(max_length=100)
    level = models.CharField(max_length=10, choices=LEVEL_CHOICES, default='easy')

    def __str__(self):
        return f"{self.question} ({self.level})"