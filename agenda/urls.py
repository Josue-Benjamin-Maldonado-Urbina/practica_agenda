from django.urls import path
from . import views
from django.contrib.auth.views import LogoutView


urlpatterns = [
    # Auth
    path("login/", views.login_view, name="login"),
    path("logout/", views.logout_view, name="logout"),

    # Inicio / Dashboard
    path("", views.inicio, name="inicio"),
    path("dashboard/", views.dashboard, name="dashboard"),

    # Contactos
    path("contactos/", views.lista_contactos, name="lista_contactos"),
    path("contactos/nuevo/", views.crear_contacto, name="crear_contacto"),
    path("contactos/editar/<int:contacto_id>/", views.editar_contacto, name="editar_contacto"),
    path("contactos/eliminar/<int:contacto_id>/", views.eliminar_contacto, name="eliminar_contacto"),

    path('logout/', LogoutView.as_view(next_page='login'), name='logout'),
]
