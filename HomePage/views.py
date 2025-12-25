from django.shortcuts import render, HttpResponse


# Create your views here.
def index(request):
    context = {
        "variable": "The 237847384783 is send by views.py"
    }
    return render(request, 'index.html', context)
    # return HttpResponse("This is homepage")


def about(request):
    return HttpResponse("This is about page")


def services(request):
    return HttpResponse("This is services page")


def contacts(request):
    return HttpResponse("This is contacts page")
