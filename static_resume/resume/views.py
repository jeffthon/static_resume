from django.shortcuts import render,HttpResponse

# Create your views here.
def home(request):
    contex={
        'name':'MICHEAL SCOTT',
        'DOB':'12-01-1996',
        'Gender':'Male',
        'skills':['web development','web scrapping','web application'],
        'education':{'Entri App':'Python full stack','Oxford University':'MBA','Cambridge University':'Computer Engineering'},
        'linkedin':'michealscottlinkedin',
        'Hobbies':['Reading','writing','coding'],
    }
    return render(request,'resume1.html',contex)
