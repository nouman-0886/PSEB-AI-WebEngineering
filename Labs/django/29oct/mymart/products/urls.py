from django.urls import path
from . import views

urlpatterns = [
    path('', views.products, name='products'),
    path('<int:pk>/', views.product_detail, name='product_detail'),
    path('create_shop/', views.create_shop, name='create_shop'),
    path('add_product/', views.add_product, name='add_product'),
    path('remove_product/<int:pk>/', views.remove_product, name='remove_product'),
    path('shops/<int:pk>/', views.shop_detail, name='shop_detail'),
]
