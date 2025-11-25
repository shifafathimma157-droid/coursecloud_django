from .models import User
from django.contrib.auth.forms import UserCreationForm


class InstructorCreationForm(UserCreationForm):
    class Meta:
        model=User
        fields=["first_name","username","email","password1","password2"]