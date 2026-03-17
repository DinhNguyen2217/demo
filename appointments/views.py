from django.shortcuts import render
import json
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.contrib.auth.models import User
from django.contrib.auth import authenticate
from rest_framework import generics, status
from rest_framework.response import Response
from .models import Appointment
from .serializers import AppointmentSerializer
from django.utils.decorators import method_decorator
from rest_framework.authentication import SessionAuthentication

class UnsafeSessionAuthentication(SessionAuthentication):
    def enforce_csrf(self, request):
        return 

@method_decorator(csrf_exempt, name='dispatch')
class AppointmentListCreate(generics.ListCreateAPIView):
    authentication_classes = [UnsafeSessionAuthentication]
    serializer_class = AppointmentSerializer

    def get_queryset(self):
        # Kiểm tra nếu Frontend gửi kèm tên user thì lọc, không thì hiện tất cả
        user = self.request.query_params.get('user')
        if user:
            return Appointment.objects.filter(user_account=user).order_by('-id')
        return Appointment.objects.all().order_by('-id')

    def create(self, request, *args, **kwargs):
        doctor = request.data.get('doctor_name')
        date = request.data.get('appointment_date')
        time = request.data.get('appointment_time')

        exists = Appointment.objects.filter(
            doctor_name=doctor,
            appointment_date=date,
            appointment_time=time
        ).exists()

        if exists:
            return Response(
                {"error": f"Bác sĩ {doctor} đã có lịch vào khung giờ này!"},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        return super().create(request, *args, **kwargs)


@method_decorator(csrf_exempt, name='dispatch')
class AppointmentRetrieveUpdateDestroy(generics.RetrieveUpdateDestroyAPIView):
    authentication_classes = [UnsafeSessionAuthentication]
    queryset = Appointment.objects.all()
    serializer_class = AppointmentSerializer

def home_view(request):
    return render(request, 'index.html')

@csrf_exempt
def register_user(request):
    if request.method == 'POST':
        try:
            data = json.loads(request.body)
            username = data.get('username')
            password = data.get('password')
            if User.objects.filter(username=username).exists():
                return JsonResponse({'error': 'Tài khoản đã tồn tại!'}, status=400)
            User.objects.create_user(username=username, password=password)
            return JsonResponse({'message': 'Thành công!'}, status=201)
        except Exception as e:
            return JsonResponse({'error': str(e)}, status=400)

@csrf_exempt
def login_user(request):
    if request.method == 'POST':
        try:
            data = json.loads(request.body)
            u = data.get('username')
            p = data.get('password')
            user = authenticate(username=u, password=p)
            if user is not None:
                return JsonResponse({'username': user.username})
            return JsonResponse({'error': 'Sai tài khoản/mật khẩu!'}, status=400)
        except:
            return JsonResponse({'error': 'Lỗi hệ thống!'}, status=400)