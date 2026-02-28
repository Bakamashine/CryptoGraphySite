from django.urls import path

from main.views import index, seven_lab_index, seven_lab_encrypt, seven_lab_decrypt

urlpatterns = [
    path("", index, name='main'),
    path("7lab", seven_lab_index, name="sevenlab"),
    path("7lab/encrypt", seven_lab_encrypt, name="sevenlab.encrypt"),
    path("7lab/decrypt", seven_lab_decrypt, name="sevenlab.decrypt")
]
