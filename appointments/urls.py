from django.urls import path
from .views import (
    AppointmentListCreate, 
    AppointmentRetrieveUpdateDestroy, 
    register_user, 
    login_user
)

urlpatterns = [
    # API quản lý lịch khám
    path('appointments/', AppointmentListCreate.as_view(), name='appointment-list-create'),
    path('appointments/<int:pk>/', AppointmentRetrieveUpdateDestroy.as_view(), name='appointment-detail'),
    
    # API Đăng nhập / Đăng ký
    path('register/', register_user, name='register'),
    path('login/', login_user, name='login'),
]
