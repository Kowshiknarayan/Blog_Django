# before writing in this file, need to write (users>models) go to (register.html) then (views in app)
from django import forms
from users.models import RegisterModel
from django.contrib.auth.forms import AuthenticationForm

class RegisterForm(forms.ModelForm):
    re_enter_password=forms.CharField(widget=forms.PasswordInput)
    class Meta:
        model=RegisterModel
        fields=['first_name','last_name','username','email','phone_no','password','re_enter_password']
        widgets = {'password':forms.PasswordInput}

class LoginForm(AuthenticationForm):
    pass
