from django.shortcuts import render,redirect
from django.views import View
from .forms import InstructorCreationForm

# Create your views here.


class InstructorCreateView(View):
    def get(self,request):
        form=InstructorCreationForm()
        return render(request,"instructor_reg.html",{"form":form})
    def post(self,request):
        form_data=InstructorCreationForm(data=request.POST)
        if form_data.is_valid():
            form_data.instance.role="Instructor"
            form_data.instance.is_superuser=True
            form_data.instance.is_staff=True
            form_data.save()
            return redirect('instrreg')
        return render(request,"instructor_reg.html",{"form":form_data})
    

