from django.shortcuts import render
from .models import ContactMessage
def home(r): return render(r,'home.html')
def about(r): return render(r,'about.html')
def services(r): return render(r,'services.html')
def service_detail(r): return render(r,'service_detail.html')
def coming_soon(r): return render(r,'coming_soon.html')
def page_404(r): return render(r,'404.html',status=404)
def contact(r):
 sent=False
 if r.method=='POST':
  ContactMessage.objects.create(name=r.POST.get('name','').strip(),email=r.POST.get('email','').strip(),service_type=r.POST.get('service_type',''),message=r.POST.get('message',''))
  sent=True
 return render(r,'contact.html',{'sent':sent})
