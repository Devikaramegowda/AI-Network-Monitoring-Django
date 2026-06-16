from django import forms
from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm

class StudentLoginForm(forms.Form):
    username = forms.CharField(max_length=150)
    password = forms.CharField(widget=forms.PasswordInput)

class StudentRegistrationForm(UserCreationForm):
    full_name = forms.CharField(max_length=200, required=False)
    email = forms.EmailField(required=True)
    student_id = forms.CharField(max_length=20)
    department = forms.CharField(max_length=100, required=False)

    class Meta:
        model = User
        fields = ('username','email','password1','password2')

    def save(self, commit=True):
        user = super().save(commit=False)
        user.email = self.cleaned_data['email']
        if commit:
            user.save()
            from .models import Student
            Student.objects.create(user=user, student_id=self.cleaned_data['student_id'], department=self.cleaned_data.get('department','Not Set'))
        return user
