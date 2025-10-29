from django.shortcuts import render
from django.views import View
from shop import models

from shop.models import category


# Create your views here.
class categoryview(View):
    def get(self, request):
        c=models.category.objects.all()
        context = {'categories':c}
        return render(request,'category.html',context)
class productview(View):
    def get(self, request,i):
        c=category.objects.get(id=i)
        context={'category':c}
        return render(request,'product.html',context)
