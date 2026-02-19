from django.contrib import admin
from django.urls import path
from cart import views
app_name = 'cart'
urlpatterns = [
    path('add_to_cart/<int:i>',views.Addtocart.as_view(),name="add_to_cart"),
    path('cart_view', views.CartView.as_view(), name="cart_view"),
    path('dec_cart/<int:i>', views.Decrement_Cart.as_view(), name="dec_cart"),
    path('delete/<int:i>', views.Delete.as_view(), name="delete"),
    path('checkout', views.Checkout.as_view(), name="checkout"),
    path('payment_success', views.Payment_success.as_view(), name="payment_success"),
    path('your_orders', views.Your_orders.as_view(), name="your_orders"),

]