from django.contrib import admin
from django.urls import path
from appointments.views import home_view # Import đúng hàm đã viết ở Bước 3

urlpatterns = [
    path('admin/', admin.site.get_urls()),
    path('', home_view, name='home_view'), # Trang chủ là form đặt lịch
]