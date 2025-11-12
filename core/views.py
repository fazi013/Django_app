from django.shortcuts import render, redirect, get_object_or_404
from .models import Product, Category

def product_list(request):
    products = Product.objects.select_related('category').all()
    return render(request, 'core/product_list.html', {'products': products})

def product_form(request, id=None):
    categories = Category.objects.all()
    if id:
        product = get_object_or_404(Product, id=id)
    else:
        product = None

    if request.method == 'POST':
        name = request.POST['name']
        price = request.POST['price']
        stock = request.POST['stock']
        category_id = request.POST['category']
        category = Category.objects.get(id=category_id)

        if product:
            product.name = name
            product.price = price
            product.stock = stock
            product.category = category
            product.save()
        else:
            Product.objects.create(name=name, price=price, stock=stock, category=category)

        return redirect('product_list')

    return render(request, 'core/product_form.html', {'product': product, 'categories': categories})