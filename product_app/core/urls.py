from django.contrib import admin
from django.urls import path
from products.views import products, ProductCreateView

urlpatterns = [
    path('products/', products, name='list_products'),
    path('products/create', ProductCreateView.as_view(), name='create_product'),
    path('admin/', admin.site.urls),
]
