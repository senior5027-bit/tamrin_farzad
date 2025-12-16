# account/forms.py

from django import forms
from django.contrib.auth.forms import UserCreationForm, UserChangeForm
from django.contrib.auth import get_user_model # این خط مهم رو اضافه کن

# با استفاده از get_user_model، مدل کاربری سفارشی خودت رو به دست میاریم
User = get_user_model()

class FarzadRegisterForm(UserCreationForm):
    # اگه فیلد ایمیل رو توی مدل User خودت اضافه کردی و میخوای توی فرم هم باشه
    # و REQUIRED_FIELDS رو در مدل User خالی گذاشتی، میتونی اینجوری Email رو اضافه کنی:
    email = forms.EmailField(label="ایمیل", max_length=254, help_text='Required. Enter a valid email address.')

    class Meta(UserCreationForm.Meta): # بهتره از Meta ی UserCreationForm ارث بری کنی
        model = User # اینجا مطمئن میشیم که از مدل User سفارشی خودت استفاده میشه
        # اگر نمیخوای username رو در فرم نمایش بدی و email رو به عنوان USERNAME_FIELD گذاشتی،
        # میتونی username رو از fields حذف کنی.
        # اما فعلاً برای اینکه فرمت با عکسی که فرستادی همخوانی داشته باشه، نگهش میداریم.
        fields = ('username', 'email', 'password', 'password2') # 'email' رو هم اینجا اضافه کردم

# اگه فرم UserChangeForm هم داری، باید همین تغییر رو براش اعمال کنی:
# class FarzadUserChangeForm(UserChangeForm):
#     class Meta(UserChangeForm.Meta):
#         model = User
#         fields = ('email', 'username', 'first_name', 'last_name') # فیلدهای مورد نظرت رو اینجا بذار
