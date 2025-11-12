from django.contrib import admin
from django.urls import path,include
from cartapp import views


urlpatterns = [
    path('',views.store,name='store'),
    path('add_product/',views.add_product,name='add_product'),
    path('edit_product/<int:id>/',views.edit_product,name='edit_product'),
    path('delete_product/<int:id>/',views.delete_product,name='delete_product'),

]