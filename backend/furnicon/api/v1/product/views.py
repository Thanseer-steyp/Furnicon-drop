from django.http import Http404
from rest_framework.generics import ListAPIView, RetrieveUpdateAPIView
from rest_framework.response import Response
from rest_framework import status
from product.models import Product
from .serializers import ProductSerializer


class ProductListAPIView(ListAPIView):
    serializer_class = ProductSerializer

    def get_queryset(self):
        drop_status = self.request.query_params.get("drop")   # live/upcoming
        drop_id = self.request.query_params.get("drop_id")    # numeric

        qs = Product.objects.filter(is_active=True, drop__is_active=True)

        if drop_status == "live":
            qs = qs.filter(drop__status="live")

        elif drop_status == "upcoming":
            qs = qs.filter(drop__status="upcoming")

        if drop_id:
            qs = qs.filter(drop_id=drop_id)

        return qs

    def list(self, request, *args, **kwargs):
        try:
            queryset = self.get_queryset()

            if not queryset.exists():
                return Response(
                    {
                        "success": True,
                        "message": "No products found",
                        "data": []
                    },
                    status=status.HTTP_200_OK
                )

            serializer = self.get_serializer(queryset, many=True, context={"request": request})

            return Response(
                {
                    "success": True,
                    "message": "Products fetched successfully",
                    "data": serializer.data
                },
                status=status.HTTP_200_OK
            )

        except Exception as e:
            return Response(
                {
                    "success": False,
                    "message": "Something went wrong while fetching products",
                    "error": str(e)
                },
                status=status.HTTP_500_INTERNAL_SERVER_ERROR
            )


class ProductRetrieveUpdateAPIView(RetrieveUpdateAPIView):
    queryset = Product.objects.filter(is_active=True, drop__is_active=True)
    serializer_class = ProductSerializer
    lookup_field = "slug"

    def retrieve(self, request, *args, **kwargs):
        try:
            product = self.get_object()
            serializer = self.get_serializer(product)

            return Response(
                {
                    "success": True,
                    "message": "Product details fetched successfully",
                    "data": serializer.data
                },
                status=status.HTTP_200_OK
            )

        except Http404:
            return Response(
                {
                    "success": False,
                    "message": "Product not found",
                    "data": None
                },
                status=status.HTTP_200_OK
    )

        except Exception as e:
            return Response(
                {
                    "success": False,
                    "message": "Something went wrong while fetching product details",
                    "error": str(e)
                },
                status=status.HTTP_500_INTERNAL_SERVER_ERROR
            )

    def update(self, request, *args, **kwargs):
        try:
            partial = kwargs.pop("partial", False)
            instance = self.get_object()

            serializer = self.get_serializer(
                instance,
                data=request.data,
                partial=partial
            )

            if not serializer.is_valid():
                return Response(
                    {
                        "success": False,
                        "message": "Validation failed",
                        "errors": serializer.errors
                    },
                    status=status.HTTP_400_BAD_REQUEST
                )

            serializer.save()

            return Response(
                {
                    "success": True,
                    "message": "Product updated successfully",
                    "data": serializer.data
                },
                status=status.HTTP_200_OK
            )

        except Http404:
            return Response(
                {
                    "success": False,
                    "message": "Product not found",
                    "data": None
                },
                status=status.HTTP_200_OK
            )

        except Exception as e:
            return Response(
                {
                    "success": False,
                    "message": "Something went wrong while updating product",
                    "error": str(e)
                },
                status=status.HTTP_500_INTERNAL_SERVER_ERROR
            )
