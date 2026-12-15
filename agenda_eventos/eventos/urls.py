from django.urls import path, re_path
from rest_framework.routers import DefaultRouter
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView
from .api import (
    CategoriaViewSet, 
    EtiquetaViewSet,
    RegistroView, 
    PerfilDetailView,
    EventoViewSet,
    ruta_no_encontrada
)

router = DefaultRouter()
router.register(r'categorias', CategoriaViewSet, basename='categoria')
router.register(r'etiquetas', EtiquetaViewSet, basename='etiqueta')
router.register(r'eventos', EventoViewSet, basename='evento')

urlpatterns = router.urls + [
    path('auth/token/', TokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('auth/token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
    path('auth/register/', RegistroView.as_view(), name='register'),
    path('auth/profile/', PerfilDetailView.as_view(), name='profile'),
    re_path(r'^.*$', ruta_no_encontrada)
]

