from rest_framework.generics import ListAPIView, RetrieveAPIView
from rest_framework.response import Response
from rest_framework import status
from drop.models import Drop
from .serializers import DropSerializer, DropDetailSerializer


class DropListAPIView(ListAPIView):
    serializer_class = DropSerializer

    def get_queryset(self):
        return Drop.objects.filter(is_active=True).order_by("-start_time")

    def list(self, request, *args, **kwargs):
        try:
            queryset = self.get_queryset()
            serializer = self.get_serializer(queryset, many=True)

            return Response(
                {
                    "success": True,
                    "message": "Drops fetched successfully",
                    "data": serializer.data
                },
                status=status.HTTP_200_OK
            )

        except Exception as e:
            return Response(
                {
                    "success": False,
                    "message": "Something went wrong while fetching drops",
                    "error": str(e)
                },
                status=status.HTTP_500_INTERNAL_SERVER_ERROR
            )


class LiveDropAPIView(ListAPIView):
    serializer_class = DropSerializer

    def get_queryset(self):
        return Drop.objects.filter(status="live", is_active=True)

    def list(self, request, *args, **kwargs):
        try:
            queryset = self.get_queryset()

            if not queryset.exists():
                return Response(
                    {
                        "success": True,
                        "message": "No live drops found",
                        "data": []
                    },
                    status=status.HTTP_200_OK
                )

            serializer = self.get_serializer(queryset, many=True)

            return Response(
                {
                    "success": True,
                    "message": "Live drops fetched successfully",
                    "data": serializer.data
                },
                status=status.HTTP_200_OK
            )

        except Exception as e:
            return Response(
                {
                    "success": False,
                    "message": "Something went wrong while fetching live drops",
                    "error": str(e)
                },
                status=status.HTTP_500_INTERNAL_SERVER_ERROR
            )


class UpcomingDropAPIView(ListAPIView):
    serializer_class = DropSerializer

    def get_queryset(self):
        return Drop.objects.filter(status="upcoming", is_active=True).order_by("start_time")

    def list(self, request, *args, **kwargs):
        try:
            queryset = self.get_queryset()

            if not queryset.exists():
                return Response(
                    {
                        "success": True,
                        "message": "No upcoming drops found",
                        "data": []
                    },
                    status=status.HTTP_200_OK
                )

            serializer = self.get_serializer(queryset, many=True)

            return Response(
                {
                    "success": True,
                    "message": "Upcoming drops fetched successfully",
                    "data": serializer.data
                },
                status=status.HTTP_200_OK
            )

        except Exception as e:
            return Response(
                {
                    "success": False,
                    "message": "Something went wrong while fetching upcoming drops",
                    "error": str(e)
                },
                status=status.HTTP_500_INTERNAL_SERVER_ERROR
            )


class DropDetailAPIView(RetrieveAPIView):
    queryset = Drop.objects.filter(is_active=True)
    serializer_class = DropDetailSerializer
    lookup_field = "slug"   # ✅ THIS IS THE FIX

    def retrieve(self, request, *args, **kwargs):
        try:
            drop = self.get_object()
            serializer = self.get_serializer(drop, context={"request": request})

            return Response(
                {
                    "success": True,
                    "message": "Drop details fetched successfully",
                    "data": serializer.data
                },
                status=status.HTTP_200_OK
            )

        except Exception as e:
            return Response(
                {
                    "success": False,
                    "message": "Something went wrong while fetching drop details",
                    "error": str(e)
                },
                status=status.HTTP_500_INTERNAL_SERVER_ERROR
            )
