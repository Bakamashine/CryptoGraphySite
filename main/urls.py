from django.urls import path
from main.views import index, SevenLabIndex, SevenLabEncrypt, SevenLabDecrypt

urlpatterns = [
    path("", index, name='main'),
    path("7lab", SevenLabIndex, name="sevenlab"),
    path("7lab/encrypt", SevenLabEncrypt, name="sevenlab.encrypt"),
    path("7lab/decrypt", SevenLabDecrypt, name="sevenlab.decrypt")
]
