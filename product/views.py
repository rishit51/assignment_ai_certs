from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from core.utils import get_active_object_or_404
from drf_yasg.utils import swagger_auto_schema
from drf_yasg import openapi
from .models import Product
from .serializers import ProductSerializer

class ProductListCreateAPIView(APIView):
    @swagger_auto_schema(
        operation_description="List all products or filter by vendor_id",
        manual_parameters=[
            openapi.Parameter('vendor_id', openapi.IN_QUERY, description="Filter products by vendor ID", type=openapi.TYPE_INTEGER)
        ],
        responses={200: ProductSerializer(many=True)}
    )
    def get(self, request):
        vendor_id = request.query_params.get('vendor_id')
        if vendor_id:
            products = Product.active.filter(
                vendor_mappings__parent_vendor_id=vendor_id,
                vendor_mappings__is_active=True
            ).distinct()
        else:
            products = Product.active.all()
        serializer = ProductSerializer(products, many=True)
        return Response(serializer.data)

    @swagger_auto_schema(
        operation_description="Create a new product",
        request_body=ProductSerializer,
        responses={201: ProductSerializer, 400: 'Bad Request (Validation Error)'}
    )
    def post(self, request):
        serializer = ProductSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class ProductDetailAPIView(APIView):
    @swagger_auto_schema(
        operation_description="Retrieve a product by ID",
        responses={200: ProductSerializer, 404: 'Not Found'}
    )
    def get(self, request, pk):
        product = get_active_object_or_404(Product, pk=pk)
        serializer = ProductSerializer(product)
        return Response(serializer.data)

    @swagger_auto_schema(
        operation_description="Update a product completely by ID",
        request_body=ProductSerializer,
        responses={200: ProductSerializer, 400: 'Bad Request', 404: 'Not Found'}
    )
    def put(self, request, pk):
        product = get_active_object_or_404(Product, pk=pk)
        serializer = ProductSerializer(product, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    @swagger_auto_schema(
        operation_description="Partial update of a product by ID",
        request_body=ProductSerializer,
        responses={200: ProductSerializer, 400: 'Bad Request', 404: 'Not Found'}
    )
    def patch(self, request, pk):
        product = get_active_object_or_404(Product, pk=pk)
        serializer = ProductSerializer(product, data=request.data, partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    @swagger_auto_schema(
        operation_description="Delete a product by ID",
        responses={204: 'No Content', 404: 'Not Found'}
    )
    def delete(self, request, pk):
        product = get_active_object_or_404(Product, pk=pk)
        product.is_active = False
        product.save()
        return Response(status=status.HTTP_204_NO_CONTENT)
