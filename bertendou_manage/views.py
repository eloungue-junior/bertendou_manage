from django.shortcuts import render




def home(request):
  
    return render(request, 'home.html')




def profile(request):
    return render(request, 'btd/hdi.html')


def gesprofile(request):
    return render(request, 'btd/gestion.html')


def product_list(request):
    products = Product.objects.all()
    return render(request, 'btd/produit.html' , {'products': products})



def product_detail(request, product_id):
    product = Product.objects.get(id=product_id)
    return render(request, 'btd/produit_detail.html' , {'product': product})    


