from django.urls import path
from .views import UserRegisterView, UserLoginView
from django.contrib.auth import views as auth_views # برای لاگ‌اوت

urlpatterns = [
    # لاگین اختصاصی حسام (با کلاس جدید)
    path('login/', UserLoginView.as_view(), name='login'),
    
    # ثبت‌نام اختصاصی حسام (با کلاس جدید)
    path('register/', UserRegisterView.as_view(), name='register'),
    
    # لاگ‌اوت (چون کدهای لاگ‌اوت ساده است، می‌تونیم از خود جنگو استفاده کنیم)
    path('logout/', auth_views.LogoutView.as_view(), name='logout'),
]