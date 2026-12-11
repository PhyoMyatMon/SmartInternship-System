from django import forms
from django.contrib.auth.forms import UserCreationForm
from .models import CustomUser, InternshipRequest

class StudentRegistrationForm(UserCreationForm):
    email=forms.EmailField(required=True)
    student_id=forms.CharField(max_length=20,required=True)
    faculty=forms.CharField(max_length=120,required=True)
    class Meta:
        model=CustomUser
        fields=("username","email","student_id","faculty","password1","password2")
    def save(self, commit=True):
        user=super().save(commit=False)
        user.email=self.cleaned_data["email"]
        user.student_id=self.cleaned_data["student_id"]
        user.faculty=self.cleaned_data["faculty"]
        if commit: user.save()
        return user

class InternshipRequestForm(forms.ModelForm):
    class Meta:
        model=InternshipRequest
        fields=("company_name","position")
