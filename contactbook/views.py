from django.shortcuts import render,redirect,HttpResponse
from .forms import Contact,ContactForm
# Create your views here.

# Adding the Contact
def add_contact(request):
    c=ContactForm()
    if request.method.lower() == 'post':
        name = request.POST.get('name')
        email = request.POST.get('email')
        phone = request.POST.get('phone')
        if phone and len(phone) == 10:
            f = ContactForm(request.POST)
            if f.is_valid():
                f.save()
                return redirect('contact')
        return HttpResponse("Kindly Provide ten digit number")
    return render(request,'add-contact.html',{'contact':c})

# Reading the contacts
def contact(request):
    c=Contact.objects.all()
    return render(request,'contact.html',{'contact':c})

# Updating the contacts
def update_contact(request,id):
    c=Contact.objects.get(id=id)
    f=ContactForm(instance=c)
    if request.method.lower() == 'post':
        name = request.POST.get('name')
        email = request.POST.get('email')
        phone = request.POST.get('phone')
        if phone and len(phone) == 10:
            f = ContactForm(request.POST)
            if f.is_valid():
                f.save()
                return redirect('contact')
        return HttpResponse("Kindly Provide ten digit number")
    return render(request,'add-contact.html',{'contact':f})

# deleting the contacts
def delete_contact(request,id):
    c=Contact.objects.get(id=id)
    c.delete()
    return redirect('contact')

