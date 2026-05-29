from django.urls import path
from . import views
app_name = 'home' 
urlpatterns = [
    path('', views.home, name='home'),
    path('location_based',views.location_based_view, name='location_based'),
    path('manifesto/<int:manifesto_id>/', views.manifesto_detail, name='manifesto_detail'),
    path('about-us/', views.about_us, name='about_us'),
    path('legal/', views.legal_page, name='legal'),
    path('representative/',views.representative,name='representative'),
    path('representative/<int:id>/', views.rep_detail, name='representative_detail'),
    path('100-day-plan/', views.hundred_day_plan, name='hundred_day_plan'),
]