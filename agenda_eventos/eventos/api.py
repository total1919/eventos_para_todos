from rest_framework import filters, viewsets, generics, permissions, status
from rest_framework.decorators import (
    api_view,
    authentication_classes,
    permission_classes
)
from rest_framework.response import Response
from .models import Categoria, Etiqueta, Evento
from .permissions import EsOrganizadorOSoloLectura
from .pagination import CustomPagination
from .serializers import (
    CategoriaSerializer, 
    RegistroSerializer, 
    UserSerializer, 
    EtiquetaSerializer,
    EventoSerializer
)

class CategoriaViewSet(viewsets.ModelViewSet):
    queryset = Categoria.objects.order_by('nombre')
    serializer_class = CategoriaSerializer
    pagination_class = None  # Desactiva la paginación para este ViewSet

    def destroy(self, request, *args, **kwargs):
        categoria = self.get_object()
        if categoria.eventos.exists():
            return Response(
                {'detail':"La categoría tiene eventos asociados y no se puede eliminar."},
                status=status.HTTP_409_CONFLICT,
            )
        return super().destroy(request, *args, **kwargs)

class EtiquetaViewSet(viewsets.ModelViewSet):
    queryset = Etiqueta.objects.order_by('nombre')
    serializer_class = EtiquetaSerializer
    pagination_class = None  # Desactiva la paginación para este ViewSet

class RegistroView(generics.CreateAPIView):
    serializer_class = RegistroSerializer
    permission_classes = [permissions.AllowAny]

class PerfilDetailView(generics.RetrieveAPIView):
    serializer_class = UserSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_object(self):
        return self.request.user

class EventoViewSet(viewsets.ModelViewSet):
    queryset = Evento.objects.all()
    serializer_class = EventoSerializer
    pagination_class = CustomPagination  # Usa la paginación personalizada
    permission_classes = [
        permissions.IsAuthenticatedOrReadOnly,
        EsOrganizadorOSoloLectura
    ]
    filter_backends = [
        filters.SearchFilter,
        filters.OrderingFilter
    ]
    search_fields = ['titulo', 'descripcion', 'lugar']
    ordering_fields = ['titulo', 'id']
    ordering = ['titulo']

    def get_queryset(self):
        queryset = Evento.objects.select_related('categoria', 'organizador').prefetch_related('etiquetas')
        params = self.request.query_params
        categoria = params.get('categoria')
        if categoria and categoria.isdigit():
            queryset = queryset.filter(categoria_id=categoria)
        if params.get("mios") == '1' and self.request.user.is_authenticated:
            queryset = queryset.filter(organizador=self.request.user)
        return queryset

    def perform_create(self, serializer):
        serializer.save(organizador=self.request.user)

@api_view(['GET','POST','PUT','PATCH','DELETE'])
@authentication_classes([])
@permission_classes([permissions.AllowAny])
def ruta_no_encontrada(request, *args, **kwargs):
    return Response({'detail': "No encontrado."}, status=status.HTTP_404_NOT_FOUND)