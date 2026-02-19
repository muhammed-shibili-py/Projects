from django import forms
from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm
from shop.models import Category,Product



class RegisterForm(UserCreationForm):
    class Meta:
        model = User
        fields = ['username', 'email','password1','password2',]

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field in self.fields.values():
            field.help_text=None

class LoginForm(forms.Form):
    username=forms.CharField(max_length=20)
    password=forms.CharField(max_length=20)

class CategoryForm(forms.ModelForm):
    class Meta:
        model=Category
        fields="__all__"

class ProductForm(forms.ModelForm):
    class Meta:
        model=Product
        fields=['name','description','price','image','stock','category']

class Addstock_Form(forms.ModelForm):
    class Meta:
        model=Product
        fields=['stock']