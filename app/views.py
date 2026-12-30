from django.shortcuts import render
from django.http import HttpResponse
from django.views.generic import View
from app.forms import *

#Returning HTTPResponse by using FBV
def FBVstring(request):
    return HttpResponse('This is FBV string')

#Returning HTTPResponse by using CBV
class CBVString(View):
    def get(self,request):
        return HttpResponse('This is CBV String')

#Rendering htmlpage by using FBV
def FBVHtmlpage(request):
    return render(request,'FBVhtml.html')


#Rendering htmlpage by using CBV
class CBVHtmlpage(View):
    def get(self,request):
        return render(request,'CBVhtml.html')

#insertion of data by using FBV
def insert_school_by_FBV(request):
    ESFO=SchoolMF()
    if request.method=='POST':
        SFDO=SchoolMF(request.POST)
        if SFDO.is_valid():
            SFDO.save()
            return HttpResponse('School is created successfully')
    d={'ESFO':ESFO}
    return render(request,'insert_school_by_FBV.html',d)

#insertion of data by using CBV
class Insert_school_by_CBV(View):
    def get(self,request):
        ESFO=SchoolMF()
        d={'ESFO':ESFO}
        return render(request,'insert_school_by_CBV.html',d)
    def post(self,request):
        SFDO=SchoolMF(request.POST)
        if SFDO.is_valid():
            SFDO.save()
            return HttpResponse('School is created successfully')