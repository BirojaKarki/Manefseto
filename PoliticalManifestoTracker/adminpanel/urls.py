from django.urls import path
from . import views
from django.views.generic import RedirectView
app_name = 'adminpanel'

urlpatterns = [
    path('', RedirectView.as_view(pattern_name='login', permanent=False)),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
     path('dashboard/', views.dashboard, name='dashboard'),

    path('add-representative/', views.add_representative, name='add_representative'),
    path('edit-representative/<int:pk>/', views.edit_representative, name='edit_representative'),
    path('delete-representative/<int:pk>/', views.delete_representative, name='delete_representative'),

    path('add-manifesto/<int:rep_id>/', views.add_manifesto, name='add_manifesto'),
    path('edit-manifesto/<int:pk>/', views.edit_manifesto, name='edit_manifesto'),
    path('delete-manifesto/<int:pk>/', views.delete_manifesto, name='delete_manifesto'),
]