from django.contrib import admin
from django.urls import path
from django.urls import include
from petaindonesia import view_peta

urlpatterns = [
    path('petaindonesia/provinsi/', view_peta.peta_provinsi, name='peta_provinsi'),
    path('petaindonesia/petani-jawa/', view_peta.petani_jawa, name='petani_jawa'),
    path('', include('petaindonesia.urls')),
    path('gempabumi/', include('gempabumi.urls')),
    path('admin/', admin.site.urls),
]