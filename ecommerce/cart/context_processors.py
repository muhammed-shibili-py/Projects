from cart.models import Cart


def count(request):
    t=0
    if request.user.is_authenticated:
       u=request.user
       try:
           c=Cart.objects.filter(user=u)

           for i in c:
               t=t + i.quantity
       except:
               pass

    return {'count':t}