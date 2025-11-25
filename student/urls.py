from django.urls import path
from .views import *


urlpatterns=[
    path('studentreg',StudentRegView.as_view(),name='stureg'),
    path('signin',SigninVew.as_view(),name='signin'),
    path('home',HomeView.as_view(),name='home'),
    path('coursedetails/<int:pk>',CourseDetails.as_view(),name='coursedetails'),
    path('addtocart/<int:pk>',AddToCartView.as_view(),name='addtocart'),
    path('cartsummary',CartSummary.as_view(),name='cartsummary'),
    path('deletecart/<int:pk>',DeleteCartView.as_view(),name='deletecart'),
    path('checkout', CheckOutView.as_view(), name='checkout'),
    path('mycourse', Mycourse.as_view(), name='mycourse'),
    path('lessondetails/<int:pk>', LessonDetailView.as_view(), name='lessondetails'),
    path('logout',LogoutView.as_view(),name='logout'),
    path('paymentverify',PaymentVerifyView.as_view(),name='paymentverify'),
]