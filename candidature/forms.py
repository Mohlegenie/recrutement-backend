from django import forms
from .models import Candidature
from captcha.fields import CaptchaField

class CandidatureForm(forms.ModelForm):
    captcha = CaptchaField()
