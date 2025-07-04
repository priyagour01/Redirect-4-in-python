from django.shortcuts import render ,redirect

# Create your views here.
# def home(request):
#     return redirect("https://familylink.google.com/")

# def home(request):
#     return redirect('redirect1')
# def redirect1(request):
#     return render(request , 'redirect1.html')

# def home(request):
#     return redirect('redirect', name='Priya',age=23)

# def redirect1(request,name,age):
#     return render(request,'redirect1.html',{'x':name,'y':age})

from django.urls import reverse

def home(request):
    # url = reverse('redirect2')
    url = reverse('redirect2',kwargs={'name':'Priya','age':23})
    return redirect(url)
def redirect2(request,name,age):
    return render(request , 'redirect2.html')