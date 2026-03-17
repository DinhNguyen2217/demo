from django.db import models

class Appointment(models.Model):
    DOCTOR_CHOICES = [
        ('NGUYÊN', 'Bác sĩ Nguyên'),
        ('SANG', 'Bác sĩ Sang'),
        ('KHÁNH', 'Bác sĩ Khánh'),
    ]
    
    STATUS_CHOICES = [
        ('pending', 'Chờ xác nhận'),
        ('confirmed', 'Đã xác nhận'),
    ]

    patient_name = models.CharField(max_length=100)
    phone = models.CharField(max_length=15)
    appointment_date = models.DateField()
    appointment_time = models.TimeField()
    doctor_name = models.CharField(max_length=50, choices=DOCTOR_CHOICES)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending')
    
    # THÊM TRƯỜNG NÀY ĐỂ PHÂN BIỆT TÀI KHOẢN
    user_account = models.CharField(max_length=100, default='admin')

    def __str__(self):
        return f"{self.patient_name} - {self.appointment_date}"
