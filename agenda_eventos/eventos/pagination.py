from rest_framework.pagination import PageNumberPagination

class CustomPagination(PageNumberPagination):
    page_size = 6  # Número de elementos por página
    page_size_query_param = 'page_size'  # Permite al cliente especificar el tamaño de página
    max_page_size = 50  # Tamaño máximo de página permitido