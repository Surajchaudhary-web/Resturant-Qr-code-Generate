from django.shortcuts import render
from .forms import QrCodeForm
import qrcode
import os
from django.conf import settings
def QrCodeView(request):
    if request.method == 'POST':
        form = QrCodeForm(request.POST)
        if form.is_valid():
            res_name = form.cleaned_data['resturant_name']
            res_url = form.cleaned_data['url']
            # print(res_name, res_url)
            qr = qrcode.make(res_url)
            file_menu = res_name.replace(" " ,"_").lower()+ '_menu.png'
            file_path = os.path.join(settings.MEDIA_ROOT, file_menu)
            qr.save(file_path)
            # print('media =', file_path)
            qr_url = os.path.join(settings.MEDIA_URL, file_menu)
            # print("url=", qr_url)
            context = {
                'res_name': res_name,
                'qr_url':qr_url,
                'file_menu':file_menu,
            }
            return render(request, "qr_result.html", context)

    else:
        form = QrCodeForm()
        return render(request, 'QrCodeView.html', {'form':form})