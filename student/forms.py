from instructor.forms import User
from django import forms
from django.contrib.auth.forms import UserCreationForm


class StudentRegForm(UserCreationForm):
    class Meta:
        model=User
        fields=["email","username","password1","password2"]

class LoginForm(forms.Form):
    username = forms.CharField(widget=forms.TextInput(attrs={"class": "form-control", "placeholder": "Enter Username"}))
    password = forms.CharField(widget=forms.PasswordInput(attrs={"class": "form-control", "placeholder": "Enter Password"}))
              