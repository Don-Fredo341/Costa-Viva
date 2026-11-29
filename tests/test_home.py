# Prueba de humo: verifica que la página de inicio responde bien.
import pytest
from django.urls import reverse


@pytest.mark.django_db  # permite a la prueba usar la base de datos
def test_home_responde_200(client):
    # "client" es un navegador falso que provee pytest-django.
    respuesta = client.get(reverse("home"))  # pide la URL llamada "home"
    # 200 significa "OK": la página cargó sin errores.
    assert respuesta.status_code == 200
