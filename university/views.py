from django.http import HttpResponse

def home(request):
    return HttpResponse("Welcome to our University Website")

def departments(request):
    dept = ['cse ', 'ece ',  'biotechnology']
    return HttpResponse(dept)

def courses(request):
    return HttpResponse("Courses offered")

def faculty(request):
    return HttpResponse("Best Faculty")

def students(request):
    return HttpResponse("We have over 5000+ students.csv")

