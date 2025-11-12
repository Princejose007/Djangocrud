from django.shortcuts import render, redirect,get_object_or_404
from .models import Product
from .forms import ProductForm



# Create your views here.


def store(request):
    products = Product.objects.all()
    return render(request, 'store.html', {'products': products})


def add_product(request):
    form = ProductForm(request.POST or None)
    if form.is_valid():
        form.save()
        return redirect('store')
    return render(request, 'add_product.html', {'form': form})


def edit_product(request, id):
    product = get_object_or_404(Product, id=id)
    form = ProductForm(request.POST or None, instance=product)
    if form.is_valid():
        form.save()
        return redirect('store')
    return render(request, 'edit.html', {'form': form})


def delete_product(request, id):
    product = get_object_or_404(Product, id=id)
    # form = ProductForm(request.POST or None, instance=product)
    if request.method == 'POST':
        product.delete()
        return redirect('store')
    return render(request, 'delect.html', {'product': product})


