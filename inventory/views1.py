from django.shortcuts import render, redirect
from django.urls import reverse_lazy
from .models import Product
from django.views.generic import CreateView, DeleteView, ListView, UpdateView

class HomeView(ListView):
    model = Product
    template_name = 'inventory/home.html'
    context_object_name = 'data'

class AddProductView(CreateView):
    model = Product
    fields = ['name', 'category', 'price']
    template_name = 'inventory/add.html'
    success_url = reverse_lazy('home')


class UpdateProductView(UpdateView):
    model = Product
    fields = ['name', 'category', 'price']
    template_name = 'inventory/update.html'
    success_url = reverse_lazy('home')


class DeleteProductView(DeleteView):
    model = Product
    template_name = 'inventory/delete.html'
    success_url = reverse_lazy('home')

