from rest_framework import serializers
from .models import Appointment

class AppointmentSerializer(serializers.ModelSerializer):
    # Đảm bảo định dạng ngày giờ chuẩn khi gửi qua API
    appointment_date = serializers.DateField(format="%Y-%m-%d", input_formats=['%Y-%m-%d'])
    appointment_time = serializers.TimeField(format="%H:%M", input_formats=['%H:%M'])

    class Meta:
        model = Appointment
        fields = '__all__'