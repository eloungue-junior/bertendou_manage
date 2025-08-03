
from django.shortcuts import render, redirect, get_object_or_404
from .models import Product, Cart, CartItem
from django.contrib.auth.models import User
from django.contrib.auth.decorators import login_required
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages
from django.contrib.auth.forms import UserCreationForm
# Create your views here.

def profile(request):
    return render(request, 'btd/hdi.html')




def product_list(request):
    products = Product.objects.all()
    return render(request, 'btd/produit.html' , {'products': products})



def product_detail(request, product_id):
    product = Product.objects.get(id=product_id)
    return render(request, 'btd/produit-detail.html' , {'product': product})

@login_required
def add_to_cart(request, product_id):
    product = get_object_or_404(Product, id=product_id)
    cart, created = Cart.objects.get_or_create(user=request.user)

    quantity = int(request.POST.get('quantity', 1))
 #verifie si l'article est deja dans le panier

    cart_item, created = CartItem.objects.get_or_create(cart=cart, product=product)
    if created:
        cart_item.quantity = quantity
   
        cart_item.save()
    return redirect('cart')
#redige vers la page panier

@login_required
def cart_view(request):
    cart, created = Cart.objects.get_or_create(user=request.user)
    items = cart.items.all()
    total = sum(item.product.price*item.quantity for item in items)
    return render(request, 'btd/cart.html', {'items': items, 'total': total})


@login_required
def deleteproduct(request, item_id):
    item = get_object_or_404(CartItem,id=item_id, cart__user=request.user)
    item.delete()
    return redirect('cart')    

def user_login(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username , password=password)
        if user is not None:
            login(request, user)
            return redirect('profile')
        else:
            messages.error(request, "Identifiants invalides") 
    return redirect('profile')          


def user_logout(request):
    logout(request)
    return redirect('profile')

def menu(request):
    return render(request, 'btd/menu.html')

def register_view(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
        return redirect('profile') 


    else:
        form = UserCreationForm()
        return render(request, 'btd/register.html', {'form': form})












