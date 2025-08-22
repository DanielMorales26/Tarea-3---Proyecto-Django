from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('home.urls')),              
    path('principal/', include('principal.urls')),  
    path('informacion/', include('informacion.urls')), 
]
