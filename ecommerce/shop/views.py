from django.contrib.auth.decorators import login_required
from django.shortcuts import render,redirect
from django.utils.decorators import method_decorator
from django.views import View
from shop.models import Category,Product
from shop.forms import RegisterForm,LoginForm,CategoryForm,ProductForm,Addstock_Form
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages

# Create your views here.
class CategoryView(View):
    def get(self, request):
        c=Category.objects.all()
        context={'category':c}
        return render(request, "category.html",context)


class ProductView(View):
    def get(self, request, i):
        b = Category.objects.get(id=i)
        d = Product.objects.filter(category=b)
        return render(request, 'product.html', {'category': b, 'products': d})

class ProductDetails(View):
    def get(self,request,i):
        p=Product.objects.get(id=i)
        context={'product':p}
        return render(request,'productdetails.html',context)

class UserRegister(View):
    def get(self,request):
        f=RegisterForm()
        context={'form':f}
        return render(request,'register.html',context)
    def post(self,request):
        f=RegisterForm(request.POST)
        if f.is_valid():
           f.save()
           return redirect('shop:login')
        return render(request, 'register.html', {'form': f})

class UserLogin(View):
    def get(self,request):
        f=LoginForm()
        context={'form':f}
        return render(request,'login.html',context)
    def post(self,request):
        f=LoginForm(request.POST)
        if f.is_valid():
            data=f.cleaned_data
            u=data['username']
            p=data['password']
            user=authenticate(username=u,password=p)
            if user:
                login(request,user)
                return redirect('category')
            else:
                messages.error(request, "Invalid Credentials")
                return redirect('shop:login')

class UserLogout(View):
    def get(self,request):
        logout(request)
        return redirect("shop:login")


from django.contrib.auth.decorators import login_required
from django.utils.decorators import method_decorator
@method_decorator(login_required,name="dispatch")
class AddProduct(View):
    def get(self,request):
        f=ProductForm()
        context={'form':f}
        return render(request,'addproduct.html',context)
    def post(self,request):
        f=ProductForm(request.POST,request.FILES)
        if f.is_valid():
             f.save()
             return redirect('shop:add_product')
        return render(request, 'addproduct.html', {'form': f})

@method_decorator(login_required,name="dispatch")

class AddCategory(View):
    def get(self,request):
        f=CategoryForm()
        context = {'form': f}
        return render(request, 'addcategory.html',context)

    def post(self, request):
        f= CategoryForm(request.POST, request.FILES)
        if f.is_valid():
            data = f.cleaned_data
            print(data)
            f.save()
            return redirect('shop:add_category')


class Add_Stock(View):
    def get(self,request,i):
        b=Product.objects.get(id=i)
        f=Addstock_Form(instance=b)
        context={'form': f}
        return render(request,'addstock.html',context)
    def post(self,request,i):
        b=Product.objects.get(id=i)
        f=Addstock_Form(request.POST,instance=b)
        if f.is_valid():
            f.save()
            return redirect('shop:details',i=i)