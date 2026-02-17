from django.contrib import admin
from django.urls import path
from qrapp import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.home, name='home'),
    path('plant/<int:id>/', views.plant_detail, name='plant_detail'),
    path('download/<int:id>/', views.download_qr, name='download_qr'),
]