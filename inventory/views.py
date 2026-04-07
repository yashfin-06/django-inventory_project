from django.shortcuts import render, redirect
from .models import Product


def dashboard(request):
    products = Product.objects.all()
    return render(request, 'inventory/dashboard.html', {'products': products})


def add_product(request):
    if request.method == "POST":
        name = request.POST.get("name")
        category = request.POST.get("category")
        price = request.POST.get("price")

        Product.objects.create(name=name, category=category, price=price)
        return redirect('home')

    return render(request, 'inventory/dashboard.html')


def update_product(request, id):
    product = Product.objects.get(id=id)

    if request.method == "POST":
        product.name = request.POST.get("name")
        product.category = request.POST.get("category")
        product.price = request.POST.get("price")
        product.save()
        return redirect('home')

    return render(request, 'inventory/update.html', {'product': product})


def delete_product(request, id):
    product = Product.objects.get(id=id)
    product.delete()
    return redirect('home')