from django.db import models
from django.contrib.auth.models import User
from django.db.models.signals import post_save
from django.dispatch import receiver
from django.db import models
from django.contrib.auth.models import User
class Profile(models.Model):
    # اتصال یک به یک یه مدل یوزر پیشفرض جنگو
    user = models.OneToOneField(User , on_delete=models.CASCADE)    # اگه یه روزی یوزری حذف شد پروفایلش هم حذف بشه
    # فیلد عکس پروفایل همراه با یک عکس پیش فرض
    image = models.ImageField(default='profile.jpg' , upload_to='profile_pice')
    # یک فیلد اختیاری برای بیو گرافی یا توضیحات کاربر
    bio = models.CharField(max_length=200 , blank=True)

    def __str__(self):
        return f'{self.user.username} Profile'
    
    '''
    هر سیگنال سه تا بازیگر اصلی داره
    1 : فرستنده(sender) : اون مدلی که اتفاق توش رخ میده
    2 : خوده سیگنال : اون اتفاقی که میوفته
    3 : گیرنده(recevier) : تابعی که گوش به زنگ نشسته که به محص رخ دادن اتفاق بیوفته
    '''
# ۱. وارد کردن ابزارهای سیگنال از خود جنگو
from django.db.models.signals import post_save
from django.dispatch import receiver

# ۲. ساختن تابع گیرنده (سنسور)
@receiver(post_save, sender=User)
def create_profile(sender, instance, created, **kwargs):
    if created:
        Profile.objects.create(user=instance)


class Profile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    # در models.py حتما این مسیر را چک کن
    image = models.ImageField(default='profile_pics/default.jpg', upload_to='profile_pics')

    def __str__(self):
        return f'{self.user.username} Profile'