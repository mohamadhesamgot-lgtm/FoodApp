from django.urls import reverse_lazy
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from django.contrib.auth.mixins import LoginRequiredMixin # برای امنیت کلاس‌ها
from .models import Item
from .forms import ItemForm
from rest_framework.generics import ListCreateAPIView #  ابزار آماده برای ساخت API لیست
from .serializers import ItemSerializer # ایمپورت کردن مترجمی که الان ساختیم
from rest_framework.generics import RetrieveUpdateDestroyAPIView # ابزار ۳ کاره برای تک‌آیتم‌ها

# ۱. نمایش لیست غذاها
class FoodListView(ListView):
    model = Item
    template_name = 'food/index.html'
    context_object_name = 'item_list'


# ۲. نمایش جزئیات یک غذا
class FoodDetailView(DetailView):
    model = Item
    template_name = 'food/detail.html'
    context_object_name = 'item'


# ۳. ساخت غذای جدید (همراه با قفلِ لاگین)
class FoodCreateView(LoginRequiredMixin, CreateView):
    model = Item
    form_class = ItemForm
    template_name = 'food/item-form.html'
    success_url = reverse_lazy('food:index') # بعد از موفقیت بره به صفحه اصلی

    # این متد دقیقا کار همون commit=False رو توی تابع انجام میده
    def form_valid(self, form):
        form.instance.user_name = self.request.user # تنظیم خودکار کاربر لاگین شده
        return super().form_valid(form)


# ۴. ویرایش غذا
class FoodUpdateView(LoginRequiredMixin, UpdateView):
    model = Item
    form_class = ItemForm
    template_name = 'food/item-form.html'
    success_url = reverse_lazy('food:index')


# ۵. حذف غذا
class FoodDeleteView(LoginRequiredMixin, DeleteView):
    model = Item
    template_name = 'food/item_delete.html'
    success_url = reverse_lazy('food:index')
    context_object_name = 'item'


# REST API VIEWS
class FoodListCreateAPIView(ListCreateAPIView):
    queryset = Item.objects.all()      # به دیتابیس میگه چه اطلاعاتی رو بکشه بیرون
    serializer_class = ItemSerializer  # به جنگو میگه با کدوم مترجم تبدیلش کنه به JSON

# REST API DETAIL VIEW
class FoodDetailAPIView(RetrieveUpdateDestroyAPIView):
    queryset = Item.objects.all()
    serializer_class = ItemSerializer