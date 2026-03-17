from django.contrib import admin
from django.urls import path, include
from appointments.views import home_view  # <-- Đảm bảo có dòng này

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/', include('appointments.urls')),
    path('', home_view, name='home'),       # <-- Dòng này giúp hết lỗi 404
]