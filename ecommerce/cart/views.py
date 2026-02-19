
from django.shortcuts import render,redirect
from django.utils.decorators import method_decorator
from django.views import View
from cart.models import Cart,Order,Order_items
from django.views.decorators.csrf import csrf_exempt
from shop.models import Product
from cart.forms import OrderForm
import razorpay



# Create your views here.
from django.contrib.auth.decorators import login_required
from django.utils.decorators import method_decorator
@method_decorator(login_required,name="dispatch")
class Addtocart(View):
    def get(self,request,i):
        #product
        p=Product.objects.get(id=i)
        #user
        u=request.user
        try:
            c=Cart.objects.get(user=u,product=p) #if yes
            c.quantity += 1 #increments quantity by one
            c.save()
        except:   #if product does not exist
            c=Cart.objects.create(user=u,product=p,quantity=1) #creates a new record with quantity=1
            c.save()
        return redirect('cart:cart_view')


class CartView(View):
    def get(self,request):
        u=request.user
        c=Cart.objects.filter(user=u)
        t=0
        for i in c:
            t=t+i.Subtotal()
        print(c)
        return render(request,'cart.html',{'cart':c,'total':t})

class Decrement_Cart(View):
    def get(self,request,i):
        p=Cart.objects.get(id=i)
        if p.quantity > 1:
           p.quantity -= 1
           p.save()
        else:
            p.delete()
        return redirect('cart:cart_view')


class Delete(View):
    def get(self,request,i):
        p=Cart.objects.get(id=i)
        p.delete()
        return redirect('cart:cart_view')

import uuid

class Checkout(View):
    def get(self,request):
        f=OrderForm()
        return render(request,'checkout.html',{'form':f})
    def post(self,request):
        f=OrderForm(request.POST)
        o = f.save(commit=False)
        u = request.user
        o.user = u
        c = Cart.objects.filter(user=u)
        total = 0
        for i in c:
            total += i.Subtotal()
        print(total)
        o.amount = total
        o.save()
        if o.payment_method == "ONLINE":
            client = razorpay.Client(auth=('rzp_test_Rn8527ex2W7BvW', 'HnEEteWVQFpAL1XXZSD4U8Qq'))

            # Razorpay needs amount in paise
            response_payment = client.order.create({
                'amount': o.amount * 100,
                'currency': 'INR'
            })
            print(response_payment)
            #retrieves the order id from the response_payment
            id=response_payment['id']
            #saves it to the order table
            o.order_id=id
            o.save()
            return render(request, 'payment.html',{'payment':response_payment})

            # COD PAYMENT
        else:
            id='ord_cod'+uuid.uuid4().hex[:14]
            o.order_id=id
            o.is_ordered=True
            o.save()
            #add products to order_items table
            for i in c:
                item = Order_items.objects.create(order=o, product=i.product, quantity=i.quantity)
                item.save()
                item.product.stock -= i.quantity
                item.product.save()
            # delete cart table
            c.delete()
            return render(request, 'payment.html')



from django.views.decorators.csrf import csrf_exempt
from django.utils.decorators import method_decorator
@method_decorator(csrf_exempt,name='dispatch')
class Payment_success(View):
    def post(self,request):
        # print(request.user.username)
        response=request.POST
        # print(response)
        id=response['razorpay_order_id']  #reads the order id from the razorpay response
        o=Order.objects.get(order_id=id)  #retrieves the order record from matching orderid
        o.is_ordered=True  #set is_ordered True
        o.save()

        #add products into order_items Table
        u=request.user
        c=Cart.objects.filter(user=u)
        for i in c:
            item=Order_items.objects.create(order=o,product=i.product,quantity=i.quantity)
            item.save()
            item.product.stock -=i.quantity
            item.product.save()
        #delete cart table
        c.delete()

        return render(request,'payment_success.html')



class Your_orders(View):
    def get(self,request):
        u=request.user
        o=Order.objects.filter(user=u)
        return render(request,'your_order.html',{'order':o})