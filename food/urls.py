from django.urls import path
from . import views

app_name = 'food'

urlpatterns = [
    path('', views.FoodListView.as_view(), name='index'),
    path('<int:pk>/', views.FoodDetailView.as_view(), name='detail'),
    path('add/', views.FoodCreateView.as_view(), name='create_item'),
    path('update/<int:pk>/', views.FoodUpdateView.as_view(), name='update_item'), # تبدیل id به pk
    path('delete/<int:pk>/', views.FoodDeleteView.as_view(), name='delete_item'), # تبدیل id به pk
    path('api/list/', views.FoodListCreateAPIView.as_view(), name='api_food_list'),
    #  آدرس API برای دیدن، ویرایش و حذف یک غذای خاص با استفاده از pk
    path('api/<int:pk>/', views.FoodDetailAPIView.as_view(), name='api_food_detail'),
]