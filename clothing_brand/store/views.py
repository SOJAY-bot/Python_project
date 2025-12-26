from django.shortcuts import render

# Create your views here.
def home(request):
    images = [
        'store/images/hero.jpeg',
        
    ]
    return render(request, 'store/home.html')

def products(request):
    return render(request, 'store/products.html')

def about(request):
    return render(request, 'store/about.html')

def contact(request):
    return render(request, 'store/contact.html')


def caps(request):
    images = [
        'store/images/cap1.jpeg',
        'store/images/cap2.jpeg',
        'store/images/cap3.jpeg',
        'store/images/cap5.jpeg',
        'store/images/cap6.jpeg',
        'store/images/cap7.jpeg',
        'store/images/cap8.jpeg',
        'store/images/cap9.jpeg',
        'store/images/cap10.jpeg',
    ]
    return render(request, 'store/caps.html', {'images': images})

def hoodies(request):
    images = [
        'store/images/hoodie1.jpeg',
        'store/images/hoodie2.jpeg',
        'store/images/hoodie3.jpeg',
        'store/images/hoodie4.jpeg',
        'store/images/hoodie5.jpeg',
    ]
    return render(request, 'store/hoodies.html', {'images': images})

def shirts(request):
    images = [
        'store/images/shirt1.jpeg',
        'store/images/shirt2.jpeg',
        'store/images/shirt3.jpeg',
        'store/images/shirt4.jpeg',
    ]
    return render(request, 'store/shirts.html', {'images': images})

def jackets(request):
    images = [
        'store/images/jacket1.jpeg',
        'store/images/jacket2.jpeg',
        'store/images/jacket3.jpeg',
        'store/images/jacket4.jpeg',
        'store/images/jacket6.jpeg',
        'store/images/jacket8.jpeg',
        'store/images/jacket9.jpeg',
        'store/images/jacket10.jpeg',
    ]
    return render(request, 'store/jacket.html', {'images' : images})