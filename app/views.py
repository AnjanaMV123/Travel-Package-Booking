from django.shortcuts import render,redirect
from app.models import User,booking,Clientreg,Package
from django.contrib.auth import login,logout,authenticate
from django.http import HttpResponse
from tkinter import messagebox
from django.utils import timezone
from datetime import timedelta
# Create your views here.
def index(request):
    return render(request,'index.html')



def logins(request):
    if request.method=='POST':
        um = request.POST['username']
        pwd = request.POST['password']

        x = authenticate(request,username=um, password=pwd)
        print(x)
        if x is not None and x.is_superuser==1:
            login(request,x)
            request.session['id'] = x.id
            return redirect(admin)
        elif x is not None and x.client=='signed in':
            login(request,x)
            request.session['id']=x.id
            return redirect(index)
        elif x is not None and x.client=='booked':
            login(request,x)
            request.session['id']=x.id
            return redirect(index)
        else:
            return HttpResponse("check")
    else:
        return render(request,'login.html')

def clientreg(request):
    if request.method=='POST':
        nm=request.POST['name']
        us=request.POST['username']
        em=request.POST['email']
        pwd=request.POST['password']
        x=User.objects.create_user(first_name=nm,password=pwd,email=em,client='signed in',username=us)
        s=Clientreg.objects.create(cid=x,name=nm,email=em,username=us)
        s.save()
        return redirect(index)
    else:
        return render(request,'signin.html')

def book(request):
    booking_confirmed=False
    if request.method == 'POST':
        # id=request.POST['id']
        us=request.POST['username']
        name=request.POST['name']
        # return_date=request.POST['return_date']
        depart_date = request.POST['depart_date']
        destination = request.POST['destination']
        # duration=request.POST['duration']
        suggestions=request.POST['suggestions']
        x=User.objects.create_user(first_name=name,client='booked',username=us)
        s=booking.objects.create(bid=x,name=name,depart_date=depart_date,destination=destination,suggestions=suggestions)
        s.save()
        booking_confirmed=True
        return render(request,'package.html',{'booking_confirmed':booking_confirmed})
        # return redirect(package)
    else:
        return render(request,'booking.html')

def admin(request):
    return render(request,'admin.html')

def advclient(request):
    x=Clientreg.objects.all()
    return render(request,'advclient.html',{'text':x})

def advbook(request):
    x=booking.objects.all()
    return render(request,'advbook.html',{'text':x})

def adddestn(request):
    if request.method=='POST':  
        name=request.POST['name']
        description=request.POST['description']
        price=request.POST['price']
        image=request.FILES['image']
        x=Package.objects.create(name=name,description=description,price=price,image=image)
        x.save()
        packages=Package.objects.all()
        # return redirect(newdest)
        return render(request,'package.html',{'new':packages})
        # return redirect(destinations)
        
    else:
        return render(request,'adddestination.html')
    
# def newdest(request):
#     a=Package.objects.all()
#     return render(request,'newdest.html',{'new':a})
    
def destinations(request):
    x=Package.objects.all()
    return render(request,'destinations.html',{'text':x})

def adeditdest(request,f):
    a=Package.objects.get(id=f)
    return render(request,'adeditpck.html',{'text':a})

def updatedest(request,g):
    if request.method=='POST':
        nm=request.POST['name']
        desc=request.POST['description']
        price=request.POST['price']
        x=Package.objects.get(id=g)
        x.name=nm
        x.description=desc
        x.price=price
        x.save()
        return redirect(destinations)
    else:
        return HttpResponse("invalid")
    
def deletedest(request,d):
    x=Package.objects.get(id=d)
    x.delete()
    return redirect(destinations)
    
def editclient(request):
    s=request.session['id']
    na=User.objects.get(id=s)
    y=Clientreg.objects.get(cid=na)
    
    # x=Clientreg.objects.get(id=c)
    return render(request,'editclient.html',{'text':y})
    
def updatecli(request,id):
    if request.method=='POST':
        nm=request.POST['name']
        em=request.POST['email']
        us=request.POST['username']
        t=Clientreg.objects.get(id=id)
        t.cid.first_name=nm
        t.cid.username=us
        t.cid.email=em
        t.cid.save()
        t.name=nm
        t.email=em
        t.save()
        return redirect(index)
    else:
        return HttpResponse("invalid")

   

def usa(request):
    return render(request,'us.html')
def uk(request):
    return render(request,'uk.html')
def australia(request):
    return render(request,'australia.html')
def india(request):
    return render(request,'india.html')
def africa(request):
    return render(request,'africa.html')
def indonesia(request):
    return render(request,'indo.html')

def service(request):
    return render(request,'service.html')

def about(request):
    return render(request,'about.html')

def package(request):
    packages=Package.objects.all()
    return render(request,'package.html',{'new':packages})
    # return render(request,'package.html')

def contact(request):
    return render(request,'contact.html')

def logouts(request):
    logout(request)
    return redirect(logins)


# def new_packages_view(request):
#     # Define "new" as packages added in the last 30 minutes (1800 seconds)
#     seconds_ago = timezone.now() - timedelta(seconds=180)
#     new_packages = Package.objects.filter(name=seconds_ago)
#     return render(request, 'newdest.html', {'packages': new_packages})

# def existing_packages_view(request):
#     # Define "existing" as packages added more than 30 minutes ago (1800 seconds)
#     seconds_ago = timezone.now() - timedelta(seconds=180)
#     existing_packages = Package.objects.filter(date_added__lt=seconds_ago)
#     return render(request, 'package.html', {'packages': existing_packages})