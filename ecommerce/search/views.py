from django.shortcuts import render
from django.views import View
from shop.models import Product
from django.db.models import Q

# Create your views here.
# class Search(View):
#     def get(self,request):
#        query=request.GET['q']
#        print(query)
#        p=Product.objects.filter(Q(name_icontains=query)
#                                 |Q(price_icontains=query)
#                                 |Q(description_icontains=query)
#                                 |Q(category_icontains=query))
#        context={'search':p}
#        return render(request,'search.html',context)

class Search(View):
    def get(self, request):
        query = request.GET.get('p', '')
        result = Product.objects.filter(Q(name__icontains=query) |
                                              Q(description__icontains=query))
        return render(request, 'search.html', {'result': result, 'query': query})