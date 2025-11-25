from django.urls import path
from .views import *

urlpatterns=[
    path("instructorregistraion",InstructorCreateView.as_view(),name="instrreg")
]