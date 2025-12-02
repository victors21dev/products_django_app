from django.shortcuts import render
from .models import Product
from django.views.generic import CreateView
from .forms import ProductForm

class ProductCreateView(CreateView):
    model = Product
    form_class = ProductForm
    success_url = '/products/'

def products(request):
    list_products = Product.objects.all()
    return render(request, 'products/list_products.html',{
        'products': list_products
    })