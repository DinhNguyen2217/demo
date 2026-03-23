from django.contrib import admin
from django.urls import path
# Import các hàm xử lý từ file views.py của app appointments
from appointments.views import home_view, doctors_page_view, price_list_view # Thêm hàm mới vào đây

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', home_view, name='home'),
    path('doi-ngu-bac-si/', doctors_page_view, name='doctors_page'), # Đặt tên là doctors_page
    path('bang-gia/', price_list_view, name='price_page'),
]