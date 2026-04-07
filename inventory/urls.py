from django.urls import path
from .views1 import AddProductView, DeleteProductView, HomeView, UpdateProductView

urlpatterns = [
    path('', HomeView.as_view(), name='home'),
    path('add/', AddProductView.as_view(), name='add'),
    path('update/<int:pk>/', UpdateProductView.as_view(), name='update'),
    path('delete/<int:pk>/', DeleteProductView.as_view(), name='delete'),
    
]