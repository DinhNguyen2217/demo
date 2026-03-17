from django.contrib import admin
from .models import Appointment

@admin.register(Appointment)
class AppointmentAdmin(admin.ModelAdmin):
    # Hiển thị các cột trùng khớp với giao diện bệnh nhân
    list_display = ('patient_name', 'phone', 'appointment_date', 'appointment_time', 'doctor_name', 'status')
    # Bộ lọc nhanh bên phải
    list_filter = ('status', 'doctor_name', 'appointment_date')
    # Cho phép bác sĩ đổi trạng thái ngay tại danh sách
    list_editable = ('status',)
    # Ô tìm kiếm tên bệnh nhân hoặc SĐT
    search_fields = ('patient_name', 'phone')