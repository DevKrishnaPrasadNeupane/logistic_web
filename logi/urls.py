from django.contrib import admin
from django.urls import path
from logi import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.home, name='home'),
    path('about/',views.about, name ='about'),
    path('contact/', views.contact, name ='contact'),
    path('clearance/', views.clearance, name = 'clearance'),
    path('Logistics_Management/', views.Logistics_Management, name = 'Logistics_Management'),
    path('Custom_Product_Services/', views.Custom_Product_Services, name ='Custom_Product_Services'),
    path('Sampling_&_Proofing_Services/', views.Sampling_Proofing_Services, name = 'Sampling_&_Proofing_Services'),
    path('warehousing/', views.warehousing, name = 'warehousing'),
    path('supply_chain_management/', views.supply_chain_management, name = 'supply_chain_management'),
    path('slider', views.slider, name = 'slider'),
    path('fleet-gallery/', views. fleet_gallery, name='fleet-gallery'),
]

