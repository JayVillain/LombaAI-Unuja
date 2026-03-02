import os
from django.shortcuts import render
from .ocr_service import read_text

def upload_view(request):
    context = {}

    if request.method == 'POST' and request.FILES.get('image'):
        image = request.FILES['image']

        # Batasi ukuran file max 2MB
        if image.size > 2 * 1024 * 1024:
            context['error'] = "File terlalu besar (max 2MB)"
            return render(request, 'upload.html', context)

        # Buat folder media jika belum ada
        os.makedirs('media', exist_ok=True)

        # Simpan sementara
        image_path = os.path.join('media', image.name)

        with open(image_path, 'wb+') as f:
            for chunk in image.chunks():
                f.write(chunk)

        # Jalankan OCR
        texts = read_text(image_path)

        context['result'] = texts

        # Hapus file setelah diproses
        os.remove(image_path)

    return render(request, 'upload.html', context)