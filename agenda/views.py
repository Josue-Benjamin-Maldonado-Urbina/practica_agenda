from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib.auth import login, logout
from django.contrib.auth.forms import AuthenticationForm
from django.contrib import messages

from .models import Contacto
from .forms import ContactoForm, DireccionForm, TelefonoFormSet
from .forms import BootstrapAuthenticationForm


# Login
def login_view(request):
    if request.user.is_authenticated:
        return redirect("dashboard")

    form = BootstrapAuthenticationForm(
        request,
        data=request.POST or None
    )

    if request.method == "POST" and form.is_valid():
        user = form.get_user()
        login(request, user)
        return redirect("dashboard")

    return render(request, "agenda/login.html", {
        "form": form
    })


# Logout
@login_required
def logout_view(request):
    logout(request)
    return redirect("login")

# Inicio → Dashboard
@login_required
def inicio(request):
    return redirect("dashboard")

# Dashboard
@login_required
def dashboard(request):
    return render(request, "agenda/dashboard.html")
  
# Listado de contactos
@login_required
def lista_contactos(request):
    contactos = Contacto.objects.all()

    return render(request, "agenda/lista_contactos.html", {
        "contactos": contactos
    })
  
# Crear contacto
@login_required
def crear_contacto(request):
    if request.method == "POST":
        contacto_form = ContactoForm(request.POST, request.FILES)
        direccion_form = DireccionForm(request.POST)
        telefono_formset = TelefonoFormSet(request.POST)

        if (
            contacto_form.is_valid()
            and direccion_form.is_valid()
            and telefono_formset.is_valid()
        ):
            # Guardar contacto
            contacto = contacto_form.save()

            # Guardar dirección
            direccion = direccion_form.save(commit=False)
            direccion.contacto = contacto
            direccion.save()

            # Guardar teléfonos
            telefonos = telefono_formset.save(commit=False)
            for telefono in telefonos:
                telefono.contacto = contacto
                telefono.save()

            messages.success(request, "Contacto creado correctamente.")

            # 👉 REDIRECCIÓN A EDITAR CONTACTO
            return redirect("editar_contacto", contacto_id=contacto.id)

    else:
        contacto_form = ContactoForm()
        direccion_form = DireccionForm()
        telefono_formset = TelefonoFormSet()

    return render(request, "agenda/crear_contacto.html", {
        "contacto_form": contacto_form,
        "direccion_form": direccion_form,
        "telefono_formset": telefono_formset,
    })

# Editar contacto
@login_required
def editar_contacto(request, contacto_id):
    contacto = get_object_or_404(Contacto, id=contacto_id)
    direccion = contacto.direccion_set.first()

    if request.method == "POST":
        contacto_form = ContactoForm(
            request.POST,
            request.FILES,
            instance=contacto
        )
        direccion_form = DireccionForm(
            request.POST,
            instance=direccion
        )
        telefono_formset = TelefonoFormSet(
            request.POST,
            instance=contacto
        )

        if (
            contacto_form.is_valid()
            and direccion_form.is_valid()
            and telefono_formset.is_valid()
        ):
            contacto_form.save()

            direccion = direccion_form.save(commit=False)
            direccion.contacto = contacto
            direccion.save()

            telefono_formset.save()

            messages.success(request, "Contacto actualizado correctamente.")
            return redirect("lista_contactos")

    else:
        contacto_form = ContactoForm(instance=contacto)
        direccion_form = DireccionForm(instance=direccion)
        telefono_formset = TelefonoFormSet(instance=contacto)

    return render(request, "agenda/editar_contacto.html", {
        "contacto_form": contacto_form,
        "direccion_form": direccion_form,
        "telefono_formset": telefono_formset,
        "contacto": contacto,
    })

# Eliminar contacto
@login_required
def eliminar_contacto(request, contacto_id):
    contacto = get_object_or_404(Contacto, id=contacto_id)
    contacto.delete()

    messages.success(request, "Contacto eliminado correctamente.")
    return redirect("lista_contactos")
