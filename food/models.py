from django.db import models
from django.contrib.auth.models import User
# اینجا ما یه دیتابیس غذا درست کردیم گفتیم که از 5 تا مشخصه تشکیل شده است 
"""
نام / توضیحات / قیمت / عکس / زمان ثبت
"""
class Item(models.Model):
    user_name = models.ForeignKey(User , on_delete=models.CASCADE , null=True , blank=True)
    item_name = models.CharField(max_length=200)
    item_desc = models.TextField()
    item_price = models.PositiveIntegerField()
    item_image = models.ImageField(upload_to='food/')
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.item_name