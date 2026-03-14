from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from core.utils import get_active_object_or_404
from drf_yasg.utils import swagger_auto_schema
from drf_yasg import openapi
from .models import Certification
from .serializers import CertificationSerializer

class CertificationListCreateAPIView(APIView):
    @swagger_auto_schema(
        operation_description="List all certifications or filter by course_id",
        manual_parameters=[
            openapi.Parameter('course_id', openapi.IN_QUERY, description="Filter certifications by course ID", type=openapi.TYPE_INTEGER)
        ],
        responses={200: CertificationSerializer(many=True)}
    )
    def get(self, request):
        course_id = request.query_params.get('course_id')
        if course_id:
            certifications = Certification.active.filter(
                course_mappings__parent_course_id=course_id,
                course_mappings__is_active=True
            ).distinct()
        else:
            certifications = Certification.active.all()
        serializer = CertificationSerializer(certifications, many=True)
        return Response(serializer.data)

    @swagger_auto_schema(
        operation_description="Create a new certification",
        request_body=CertificationSerializer,
        responses={201: CertificationSerializer, 400: 'Bad Request (Validation Error)'}
    )
    def post(self, request):
        serializer = CertificationSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class CertificationDetailAPIView(APIView):
    @swagger_auto_schema(
        operation_description="Retrieve a certification by ID",
        responses={200: CertificationSerializer, 404: 'Not Found'}
    )
    def get(self, request, pk):
        certification = get_active_object_or_404(Certification, pk=pk)
        serializer = CertificationSerializer(certification)
        return Response(serializer.data)

    @swagger_auto_schema(
        operation_description="Update a certification completely by ID",
        request_body=CertificationSerializer,
        responses={200: CertificationSerializer, 400: 'Bad Request', 404: 'Not Found'}
    )
    def put(self, request, pk):
        certification = get_active_object_or_404(Certification, pk=pk)
        serializer = CertificationSerializer(certification, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    @swagger_auto_schema(
        operation_description="Partial update of a certification by ID",
        request_body=CertificationSerializer,
        responses={200: CertificationSerializer, 400: 'Bad Request', 404: 'Not Found'}
    )
    def patch(self, request, pk):
        certification = get_active_object_or_404(Certification, pk=pk)
        serializer = CertificationSerializer(certification, data=request.data, partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    @swagger_auto_schema(
        operation_description="Delete a certification by ID",
        responses={204: 'No Content', 404: 'Not Found'}
    )
    def delete(self, request, pk):
        certification = get_active_object_or_404(Certification, pk=pk)
        certification.is_active = False
        certification.save()
        return Response(status=status.HTTP_204_NO_CONTENT)
