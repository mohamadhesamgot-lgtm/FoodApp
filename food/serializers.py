from rest_framework import serializers
from .models import Item

class ItemSerializer(serializers.ModelSerializer):
    # این فیلد رو می‌نویسیم تا به جای آی‌دیِ کاربر، اسم کاربری‌اش (مثلا hesam) توی JSON نشون داده بشه
    user_name = serializers.ReadOnlyField(source = 'user_name.username')

    class Meta:
        model = Item
        # مشخص می‌کنیم چه فیلدهایی از چیزبرگر و بقیه غذاها توی دیتای API نمایش داده بشن
        fields = ['id', 'user_name', 'item_name', 'item_desc', 'item_price', 'item_image']