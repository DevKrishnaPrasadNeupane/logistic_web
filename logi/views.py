from django.shortcuts import render
from .models import Slider
from django.http import HttpResponse
from .models import FleetImage

def home(request):
    return render(request, 'core/index.html')

def about(request):
    return render(request, 'core/about.html')

def contact(request):
    return render(request, 'core/contact.html')


def clearance(request):
    return render(request, 'core/clearance.html')

def Logistics_Management(request):
    return render(request, 'core/Logistics Management.html')

def Custom_Product_Services(request):
    return render(request,'core/Custom Product Services.html')

def Sampling_Proofing_Services(request):
    return render(request, 'core/Sampling & Proofing Services.html')

def warehousing(request):
    return render(request, 'core/warehousing.html')

def supply_chain_management(request):
    return render(request, 'core/supply_chain_management.html')



from .models import Slider

def slider(request):
    sliders = Slider.objects.all()  # fetch all slider items from DB
    context = {
        'sliders': sliders,  # pass them to template
    }
    return render(request, 'index.html', context)





def fleet_gallery(request):
    images = FleetImage.objects.all().order_by('-created_at')
    return render(request, 'index..html', {'images': images})
