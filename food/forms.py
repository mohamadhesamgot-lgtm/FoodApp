from django import forms
from .models import Item
# به جنگو گفتیم که برو نگا کن مدل ایتم من چه فیلد هایی داره خودش فرمش رو برای من می سازه
class ItemForm(forms.ModelForm):
    class Meta:
        model = Item
        fields = ['item_name', 'item_desc', 'item_price', 'item_image']