from django.shortcuts import render

# Create your views here.
def home(request):
    return render(request,'home.html')
def about(request):
    return render(request, 'aboutus.html')
def ourservices(request):
    return render(request, 'ourservices.html')
def products(request):
    return render(request, 'products.html')
def contacts(request):
    return render(request, 'contacts.html')
def gallary(request):
    return render(request, 'gallary.html')



