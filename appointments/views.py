from django.shortcuts import render, redirect
from django.contrib import messages
from .models import Appointment

def home_view(request):
    if request.method == "POST":
        # 1. Lấy dữ liệu từ các ô nhập (dựa trên thuộc tính 'name' trong HTML)
        gender = request.POST.get('gender')
        fullname = request.POST.get('fullname')
        phone = request.POST.get('phone')
        service = request.POST.get('service')
        branch = request.POST.get('branch')
        appointment_date = request.POST.get('appointment_date')
        note = request.POST.get('note')
        
        # 2. Kiểm tra các trường bắt buộc (Họ tên và Số điện thoại)
        if fullname and phone:
            # Xử lý ngày hẹn: Nếu khách không chọn, để giá trị None (Tránh lỗi định dạng ngày)
            if not appointment_date:
                appointment_date = None

            # 3. Lưu vào Database
            Appointment.objects.create(
                gender=gender,
                fullname=fullname,
                phone=phone,
                service=service,
                branch=branch,
                appointment_date=appointment_date,
                note=note
            )
            
            # 4. Thông báo thành công (Để kích hoạt Popup Modal bạn đã làm)
            messages.success(request, "Success")
            return redirect('home')
        else:
            messages.error(request, "Vui lòng nhập đầy đủ Họ tên và Số điện thoại!")

    return render(request, 'index.html')

# --- HÀM MỚI THÊM VÀO ĐỂ HIỂN THỊ TRANG ĐỘI NGŨ BÁC SĨ ---
def doctors_view(request):
    """
    Hàm này sẽ trả về giao diện danh sách bác sĩ kèm bằng cấp 
    giống như mẫu Nha Khoa Kim bạn đã chọn.
    """
    return render(request, 'doctors.html')
def doctors_view(request):
    return render(request, 'doctors.html')
def doctors_page_view(request):
    return render(request, 'doctors.html')
def price_list_view(request):
    return render(request, 'price_list.html')