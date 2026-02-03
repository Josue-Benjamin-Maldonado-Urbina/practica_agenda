from django import forms
from django.forms import inlineformset_factory
from .models import Contacto, Direccion, Telefono
from django.contrib.auth.forms import AuthenticationForm

class ContactoForm(forms.ModelForm):
    class Meta:
        model = Contacto
        fields = [
            "nombre",
            "apellidos",
            "fotografia",
            "fecha_nacio",
        ]


class DireccionForm(forms.ModelForm):
    class Meta:
        model = Direccion
        exclude = ("contacto",)


TelefonoFormSet = inlineformset_factory(
    Contacto,
    Telefono,
    fields=("tipo", "alias", "numero"),
    extra=1,
    can_delete=True
)

class BootstrapAuthenticationForm(AuthenticationForm):
    username = forms.CharField(
        widget=forms.TextInput(attrs={
            "class": "form-control",
            "placeholder": "Usuario"
        })
    )
    password = forms.CharField(
        widget=forms.PasswordInput(attrs={
            "class": "form-control",
            "placeholder": "Contraseña"
        })
    )
