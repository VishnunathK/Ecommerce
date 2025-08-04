from django.urls import path
from myapp import views

urlpatterns=[
    path("index/",views.index,name="index"),
    path("",views.signin,name="signin"),
    path("userdata/",views.userdata,name="userdata"),
    path("login/",views.login,name="login"),
    path("logout/",views.logout,name="logout"),
    path("contact/",views.contact,name="contact"),
    path("contactdata/",views.contactdata,name="contactdata"),
    path("checkout/",views.checkout,name="checkout"),
    path("cart/",views.cart,name="cart"),
    path("detail/<int:product_id>",views.detail,name="detail"),
    path("categories/<catname>",views.categories,name="categories"),
    path('add-to-cart/', views.add_to_cart, name='add_to_cart'),
    path("remove/<int:i_id>/", views.remove_cart_item, name="remove_cart_item"),
    path("place_order/", views.place_order, name="place_order")

]