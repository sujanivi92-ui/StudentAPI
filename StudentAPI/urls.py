from django.contrib import admin
from django.urls import path, include
from django.http import HttpResponse

def home(request):
    return HttpResponse("""
        <h2>Welcome to the Student Management API!</h2>
        <p>Use <a href="/api/students/">/api/students/</a> to access the API.</p>
    """)

urlpatterns = [
    path('', home),  # Homepage
    path('admin/', admin.site.urls),
    path('api/', include('students.urls')),  # ✅ Include your app URLs
]
