from django.shortcuts import render
from django.http import HttpResponse


def home(request):
    return render(request, 'home.html')


def about(request):
    return render(request, 'about.html')


def project(request, id):
    return render(request, 'project.html', {"id": id})


def info(request):

    ip = request.META.get('REMOTE_ADDR')
    browser = request.META.get('HTTP_USER_AGENT')

    return HttpResponse(f"""
    <h2>Пайдаланушы туралы ақпарат</h2>
    <p>IP: {ip}</p>
    <p>Browser: {browser}</p>
    """)