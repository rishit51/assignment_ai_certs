from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from core.utils import get_active_object_or_404
from drf_yasg.utils import swagger_auto_schema
from drf_yasg import openapi
from .models import VendorProductMapping
from .serializers import VendorProductMappingSerializer

class VendorProductMappingListCreateAPIView(APIView):
    @swagger_auto_schema(
        operation_description="List all Vendor-Product mappings",
        responses={200: VendorProductMappingSerializer(many=True)}
    )
    def get(self, request):
        mappings = VendorProductMapping.active.all()
        serializer = VendorProductMappingSerializer(mappings, many=True)
        return Response(serializer.data)

    @swagger_auto_schema(
        operation_description="Create a new Vendor-Product mapping",
        request_body=VendorProductMappingSerializer,
        responses={201: VendorProductMappingSerializer, 400: 'Bad Request (Validation Error)'}
    )
    def post(self, request):
        serializer = VendorProductMappingSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class VendorProductMappingDetailAPIView(APIView):
    @swagger_auto_schema(
        operation_description="Retrieve a Vendor-Product mapping by ID",
        responses={200: VendorProductMappingSerializer, 404: 'Not Found'}
    )
    def get(self, request, pk):
        mapping = get_active_object_or_404(VendorProductMapping, pk=pk)
        serializer = VendorProductMappingSerializer(mapping)
        return Response(serializer.data)

    @swagger_auto_schema(
        operation_description="Update a Vendor-Product mapping completely by ID",
        request_body=VendorProductMappingSerializer,
        responses={200: VendorProductMappingSerializer, 400: 'Bad Request', 404: 'Not Found'}
    )
    def put(self, request, pk):
        mapping = get_active_object_or_404(VendorProductMapping, pk=pk)
        serializer = VendorProductMappingSerializer(mapping, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    @swagger_auto_schema(
        operation_description="Partial update of a Vendor-Product mapping by ID",
        request_body=VendorProductMappingSerializer,
        responses={200: VendorProductMappingSerializer, 400: 'Bad Request', 404: 'Not Found'}
    )
    def patch(self, request, pk):
        mapping = get_active_object_or_404(VendorProductMapping, pk=pk)
        serializer = VendorProductMappingSerializer(mapping, data=request.data, partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    @swagger_auto_schema(
        operation_description="Delete a Vendor-Product mapping by ID",
        responses={204: 'No Content', 404: 'Not Found'}
    )
    def delete(self, request, pk):
        mapping = get_active_object_or_404(VendorProductMapping, pk=pk)
        mapping.is_active = False
        mapping.save()
        return Response(status=status.HTTP_204_NO_CONTENT)
