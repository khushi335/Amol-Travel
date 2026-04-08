from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),  # changed here
    path('about/', views.about, name='about'),
    path('services/', views.services, name='services'),
    path('packages/', views.packages, name='packages'),
    path('blog/', views.blog_grid, name='blog_grid'),
    path('blog_detail/', views.blog_detail, name='blog'),
    path('destination/', views.destination, name='destination'),
    path('travel-guides/', views.travel_guides, name='travel_guides'),
    path('testimonial/', views.testimonial, name='testimonial'),
    path('contact/', views.contact, name='contact'),
    path('booking/', views.booking, name='booking'),
    path('success/', views.success, name='success'),

]
