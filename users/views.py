from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login
from django.views import View # کلاس پایه جنگو برای ویوها
from .forms import RegisterForm

# ---------------- LOGIN (CBV) ----------------
class UserLoginView(View):
    
    # متد GET: وقتی کاربر فقط صفحه لاگین رو باز میکنه
    def get(self, request):
        return render(request, 'accounts/login.html')

    # متد POST: وقتی کاربر فرم رو پر میکنه و دکمه ورود رو میزنه
    def post(self, request):
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)
            return redirect('food:index')

        return render(request, 'accounts/login.html', {
            'error': 'Username or password is incorrect'
        })


# ---------------- REGISTER (CBV) ----------------
class UserRegisterView(View):
    
    # متد GET: نمایش فرم خالی ثبت‌نام
    def get(self, request):
        form = RegisterForm()
        return render(request, 'accounts/register.html', {'form': form})

    # متد POST: دریافت داده‌ها و ساخت کاربر جدید
    def post(self, request):
        form = RegisterForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('login')
        
        # اگر فرم نامعتبر بود، دوباره فرم رو با ارورهاش نشون بده
        return render(request, 'accounts/register.html', {'form': form})