from django import forms
from django.contrib.auth.forms import AuthenticationForm
from .models import User, Contact, Course, Student

# ------------------------------
# Base Registration Form
# ------------------------------
class BaseRegistrationForm(forms.ModelForm):
    password = forms.CharField(
        widget=forms.PasswordInput(attrs={'class':'form-control'}),
        label="Password"
    )
    confirm_password = forms.CharField(
        widget=forms.PasswordInput(attrs={'class':'form-control'}),
        label="Confirm Password"
    )

    def clean(self):
        cleaned_data = super().clean()
        password = cleaned_data.get("password")
        confirm_password = cleaned_data.get("confirm_password")
        if password != confirm_password:
            raise forms.ValidationError("Passwords do not match")
        return cleaned_data

    def save(self, commit=True):
        user = super().save(commit=False)
        user.set_password(self.cleaned_data["password"])  # Proper password hashing
        if commit:
            user.save()
        return user

# ------------------------------
# Teacher Registration Form
# ------------------------------
class TeacherRegistrationForm(BaseRegistrationForm):
    class Meta:
        model = User
        fields = ['full_name', 'email', 'phone', 'subject', 'experience', 'password']
        widgets = {
            'full_name': forms.TextInput(attrs={'class':'form-control'}),
            'email': forms.EmailInput(attrs={'class':'form-control'}),
            'phone': forms.TextInput(attrs={'class':'form-control'}),
            'subject': forms.TextInput(attrs={'class':'form-control'}),
            'experience': forms.NumberInput(attrs={'class':'form-control'}),
        }

class TeacherLoginForm(forms.Form):
    t_email = forms.EmailField(label="Email", widget=forms.EmailInput(attrs={'class': 'form-control'}))
    t_password = forms.CharField(label="Password", widget=forms.PasswordInput(attrs={'class': 'form-control'}))

# ------------------------------
# Student Registration Form
# ------------------------------

class StudentRegistrationForm(forms.ModelForm):
    class Meta:
        model = User
        fields = ['full_name', 'email', 'phone', 'course', 'age', 'password']
        widgets = {
            'full_name': forms.TextInput(attrs={'class': 'form-control'}),
            'email': forms.EmailInput(attrs={'class': 'form-control'}),
            'phone': forms.TextInput(attrs={'class': 'form-control'}),
            'course': forms.TextInput(attrs={'class': 'form-control'}),
            'age': forms.NumberInput(attrs={'class': 'form-control'}),
            'password': forms.PasswordInput(attrs={'class': 'form-control'}),
        }

# ------------------------------
# Login Form
# ------------------------------
class StudentLoginForm(forms.Form):
    s_email = forms.EmailField(label="Email", widget=forms.EmailInput(attrs={
        "class": "form-control",
        "placeholder": "Enter your email"
    }))
    s_password = forms.CharField(label="Password", widget=forms.PasswordInput(attrs={
        "class": "form-control",
        "placeholder": "Enter your password"
    }))

# ------------------------------
# Contact Form
# ------------------------------
class ContactForm(forms.ModelForm):
    class Meta:
        model = Contact
        fields = ['name', 'email', 'subject', 'message']
        widgets = {
            'name': forms.TextInput(attrs={'class':'form-control'}),
            'email': forms.EmailInput(attrs={'class':'form-control'}),
            'subject': forms.TextInput(attrs={'class':'form-control'}),
            'message': forms.Textarea(attrs={'class':'form-control', 'rows':4}),
        }

# ------------------------------
# Course Form
# ------------------------------
class CourseForm(forms.ModelForm):
    class Meta:
        model = Course
        fields = ['title', 'description']
        widgets = {
            'title': forms.TextInput(attrs={'class':'form-control'}),
            'description': forms.Textarea(attrs={'class':'form-control', 'rows':4}),
        }

# ------------------------------
# Student Form (Admin / CRUD)
# ------------------------------
class StudentForm(forms.ModelForm):
    class Meta:
        model = Student
        fields = ['name', 'email', 'phone', 'course']
        widgets = {
            'name': forms.TextInput(attrs={'class':'form-control'}),
            'email': forms.EmailInput(attrs={'class':'form-control'}),
            'phone': forms.TextInput(attrs={'class':'form-control'}),
            'course': forms.TextInput(attrs={'class':'form-control'}),
        }

class DynamicQuizForm(forms.Form):
    """
    Construct fields dynamically from a queryset of QuizQuestion.
    Each field name: q_<id>
    """
    def __init__(self, *args, questions_queryset=None, **kwargs):
        super().__init__(*args, **kwargs)
        if questions_queryset is None:
            questions_queryset = QuizQuestion.objects.none()
        for q in questions_queryset:
            field_name = f"q_{q.id}"
            self.fields[field_name] = forms.CharField(
                label=q.text,
                required=False,
                widget=forms.TextInput(attrs={"class": "form-control", "placeholder": "Type your answer..."}),
                max_length=500,
            )