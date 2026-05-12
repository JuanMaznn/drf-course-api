from django.http import JsonResponse
from api.serializers import ProductSerializer
from api.models import Product

from rest_framework.response import Response
from rest_framework.decorators import api_view

from django.shortcuts import get_object_or_404
"""
def product_list(request):
    products = Product.objects.all()
    serializer = ProductSerializer(products, many=True)
    return JsonResponse( {
        'data': serializer.data
    })
"""

@api_view(['GET'])
def product_list(request):
    product = Product.objects.all()
    serializer = ProductSerializer(product, many=True)
    return Response(serializer.data)

# obtener una respuesta para un solo producto en funcion de su clave principal
@api_view(['GET'])
def product_detail(request, pk):
    product = get_object_or_404(Product, pk=pk)
    serializer = ProductSerializer(product)
    return Response(serializer.data)
