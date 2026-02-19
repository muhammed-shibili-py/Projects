from django.contrib import admin
from django.urls import path
from shop import views
app_name = 'shop'
urlpatterns = [
    path('product/<int:i>/',views.ProductView.as_view(),name='product'),
    path('details/<int:i>/', views.ProductDetails.as_view(), name='details'),
    path('register', views.UserRegister.as_view(), name="register"),
    path('login', views.UserLogin.as_view(), name="login"),
    path('logout', views.UserLogout.as_view(), name="logout"),
    path('add_product', views.AddProduct.as_view(), name="add_product"),
    path('add_category', views.AddCategory.as_view(), name="add_category"),
    path('add_stock/<int:i>/', views.Add_Stock.as_view(), name="add_stock"),

]