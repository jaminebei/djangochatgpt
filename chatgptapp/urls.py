from django.urls import path

from chatgptapp import views


urlpatterns = [
    path('',views.home,name='my_home'),
    path('about/',views.about,name='my_about'),
    path('ourservices/',views.ourservices,name='my_services'),

    path('products/',views.products,name='my_products'),
    path('contacts/', views.contacts, name='contacts'),
    path('gallary/', views.gallary, name='gallary'),



]