from django.shortcuts import render,redirect
from django.views import View
from .forms import *
from django.urls import reverse,reverse_lazy
from django.views.generic import CreateView,FormView,TemplateView,ListView,DetailView
from django.contrib.auth import authenticate,login,logout
from instructor.models import *
from django.db.models import aggregates,Sum
from student.auth_decorator import signin_requied
from django.utils.decorators import method_decorator
from decouple import config
import razorpay
# Create your views here.
RAZORPAY_KEY_ID = config('RAZORPAY_KEY_ID')
RAZORPAY_KEY_SECRET = config('RAZORPAY_KEY_SECRET')



class StudentRegView(CreateView):
        template_name="studentreg.html"
        form_class=StudentRegForm
        success_url=reverse_lazy("signin")


class SigninVew(FormView):
    template_name="signin.html"
    form_class=LoginForm

    def post(self,request,*args,**kwargs):
        form_data=LoginForm(data=request.POST)
        if form_data.is_valid():
            uname=form_data.cleaned_data.get('username')
            pswd=form_data.cleaned_data.get('password')
            user=authenticate(request,username=uname,password=pswd)
            if user:
                login(request,user)
                if user.role=="Student":
                    return redirect("home")
                else:
                    return redirect(reverse('admin:login'))
            else:
                return redirect('stu-signin')
        else:
            return render(request,"signin.html",{"form":form_data})      
        
@method_decorator(signin_requied,name='dispatch')
class HomeView(ListView):
    template_name="home.html" 
    queryset=Courses.objects.all()
    context_object_name="courses" 

@method_decorator(signin_requied,name='dispatch')
class CourseDetails(DetailView):
    template_name="course_det.html"   
    queryset=Courses.objects.all()  

@method_decorator(signin_requied,name='dispatch')
class AddToCartView(View):
    def get(self,request,*args,**kwargs):
        id=kwargs.get('pk')
        c_obj=Courses.objects.get(id=id) 
        user_object=request.user
        cartitem,created=Cart.objects.get_or_create(course_object=c_obj,user_object=user_object)
        print(created,"--------")
        return redirect("home")


@method_decorator(signin_requied,name='dispatch')
class CartSummary(View):
    def get(self,request):
        qs=request.user.basket.all()
        cart_total = qs.aggregate(total=Sum('course_object__price')).get('total')
        return render(request,'cartsummary.html',{'carts':qs, "basket_total": cart_total})
    
@method_decorator(signin_requied,name='dispatch')
class DeleteCartView(View):
    def get(self,request,*args,**kwargs):
        id=kwargs.get('pk')
        Cart.objects.get(id=id).delete()
        return redirect('cartsummary')
    

@method_decorator(signin_requied,name='dispatch')
class CheckOutView(View):
    def get(self,request,*args,**kwargs):
        basket_items=request.user.basket.all()
        order_total=sum([ci.course_object.price for ci in basket_items])
        order_instance=Order.objects.create(student=request.user,total=order_total)
        for ci in basket_items:
            order_instance.course_object.add(ci.course_object)
            ci.delete()
        
        if order_total>0:
            client = razorpay.Client(auth=(RAZORPAY_KEY_ID, RAZORPAY_KEY_SECRET))
            data = { "amount": int(order_total*100), "currency": "INR", "receipt": "order_rcptid_11" }
            payment = client.order.create(data=data)  

            rzp_id=payment.get('id')
            order_instance.rzr_order_id=rzp_id

            context={
                "rzp_key_id":RAZORPAY_KEY_ID,
                "amount":int(order_total*100),
                "rzp_order_id":rzp_id
            }
            order_instance.save()
            return render(request,"payment.html",context)
        return redirect('home')
    

@method_decorator(signin_requied,name='dispatch')
class Mycourse(View):
    def get(self, request, *args, **kwargs):
        orders= Order.objects.filter(student=request.user)
        return render(request, "mycourse.html", {"orders": orders})
    


@method_decorator(signin_requied,name='dispatch')
class LessonDetailView(View):
    def get(self,request,*args,**kwargs): 
        cid=kwargs.get('pk')
        course_instance=Courses.objects.get(id=cid)
        quer_params=request.GET
        module_id=quer_params.get('module') if 'module' in quer_params else course_instance.modules.all().first().id
        module_instance=Module.objects.get(id=module_id,course_obj=course_instance)
        lesson_id=quer_params.get('lesson') if 'lesson' in quer_params else module_instance.lessons.all().first().id
        lesson_instance=Lesson.objects.get(id=lesson_id,module_obj=module_instance)
        return render(request,"lesson_det.html",{"course":course_instance,"lesson":lesson_instance})
    

@method_decorator(signin_requied,name='dispatch')
class LogoutView(View):
    def get(self,request,*args,**kwargs):
        logout(request)
        return redirect('signin')
    
from django.views.decorators.csrf import csrf_exempt

@method_decorator(csrf_exempt,name='dispatch')
class PaymentVerifyView(View):
    def post(self,request,*args,**kwargs)  :
        print(request.post,'+++++++++++++++++++')  
        return redirect('home')

