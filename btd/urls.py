from django.urls import path
from .views import profile, product_list, product_detail,cart_view, add_to_cart, deleteproduct, user_login, user_logout, menu, register_view


urlpatterns = [
  path('profile', profile, name='profile'),
  path('produits', product_list, name='produit-page'),
  path('produit/<int:product_id>/', product_detail, name='produit-detail'),
  path('panier/', cart_view, name='cart'),
  path('ajouter au panier/<int:product_id>/', add_to_cart, name='add_to_cart'),
  path('supprimer du panier/<int:item_id>/', deleteproduct, name='delete'),
  path('connexion/', user_login , name='connexion'),
  path('deconnexion/', user_logout , name='deconnexion'),
  path('menu', menu , name='menu'),
  path('inscription', register_view , name='signup'),





  


     

]