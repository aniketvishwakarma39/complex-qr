from django.shortcuts import render, get_object_or_404
from django.http import HttpResponse
from .models import PlantQR
import qrcode
from io import BytesIO
import base64


def home(request):
    qr_image = None
    link = None
    pid = None

    if request.method == "POST":
        batch = request.POST.get("batch")
        group = request.POST.get("group")
        plant = request.POST.get("plant")
        description = request.POST.get("description")

        students_list = []

        for i in range(1, 16):
            name = request.POST.get(f"student{i}")
            enroll = request.POST.get(f"enroll{i}")
            if name and enroll:
                students_list.append(f"{name} - {enroll}")

        students_text = "\n".join(students_list)

        obj = PlantQR.objects.create(
            batch=batch,
            group=group,
            plant_name=plant,
            description=description,
            students=students_text
        )

        pid = obj.id

        link = request.build_absolute_uri(f"/plant/{obj.id}/")

        qr = qrcode.make(link)
        buffer = BytesIO()
        qr.save(buffer, format="PNG")
        qr_image = base64.b64encode(buffer.getvalue()).decode()

    return render(request, "home.html", {
        "qr": qr_image,
        "link": link,
        "pid": pid
    })


def plant_detail(request, id):
    plant = get_object_or_404(PlantQR, id=id)
    students = plant.students.split("\n") if plant.students else []

    return render(request, "detail.html", {
        "plant": plant,
        "students": students
    })



def download_qr(request, id):
    obj = get_object_or_404(PlantQR, id=id)

    link = request.build_absolute_uri(f"/plant/{obj.id}/")

    qr = qrcode.make(link)
    buffer = BytesIO()
    qr.save(buffer, format="PNG")

    response = HttpResponse(buffer.getvalue(), content_type="image/png")
    response["Content-Disposition"] = 'attachment; filename="plant_qr.png"'
    return response