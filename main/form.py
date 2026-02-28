from django import forms


class InputFieldLower(forms.CharField):
    def to_python(self, value):
        return value.lower()


class SevenLabFormEncryptor(forms.Form):
    text = InputFieldLower(required=True, label="Enter text for make cipher",
                           widget=forms.TextInput(attrs={"class": "form-control"}))
    key = InputFieldLower(required=True, label="Enter key",
                          widget=forms.TextInput(attrs={"class": "form-control"}))


class SevenLabFormDecryptor(forms.Form):
    text = InputFieldLower(required=True, label="Enter text for decrypt",
                           widget=forms.TextInput(attrs={"class": "form-control"}))
    key = InputFieldLower(required=True, label="Enter key",
                          widget=forms.TextInput(attrs={"class": "form-control"}))
