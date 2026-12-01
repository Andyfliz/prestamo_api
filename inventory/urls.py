
from rest_framework.routers import DefaultRouter

from .views import (
    PersonaViewSet,
    TerrenoViewSet,
    ViviendaViewSet,
    PersonaViviendaViewSet,
    AdministracionTerrenoViewSet,
    TrabajadorTerrenoViewSet,
    PuntoAccesoViewSet,
    CredencialViewSet,
    IntentoAccesoViewSet,
)


router = DefaultRouter()

router.register("personas", PersonaViewSet)
router.register("terrenos", TerrenoViewSet)
router.register("viviendas", ViviendaViewSet)
router.register("persona-viviendas", PersonaViviendaViewSet)
router.register("administraciones", AdministracionTerrenoViewSet)
router.register("trabajadores", TrabajadorTerrenoViewSet)
router.register("accesos", PuntoAccesoViewSet)
router.register("credenciales", CredencialViewSet)
router.register("intentos-acceso", IntentoAccesoViewSet)


urlpatterns = router.urls
