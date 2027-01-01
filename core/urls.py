from django.urls import path
from . import views
urlpatterns=[
 path('',views.home,name='home'),
 path('about/',views.about,name='about'),
 path('services/',views.services,name='services'),
 path('services/detail/',views.service_detail,name='service_detail'),
 path('contact/',views.contact,name='contact'),
 path('coming-soon/',views.coming_soon,name='coming_soon'),
 path('404/',views.page_404,name='page_404'),
]
