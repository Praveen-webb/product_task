from django.urls import path
from . import views

urlpatterns = [
    path('product/', views.product_list, name='product_list'),
    path('product/add/', views.add_product, name='add_product'),
    path('product/<int:product_id>/edit/', views.edit_product, name='edit_product'),
    path('product/<int:product_id>/delete/', views.delete_product, name='delete_product'),
    path('login/', views.login_view, name='login'),
    path('profile/', views.profile_view, name='profile'),
]