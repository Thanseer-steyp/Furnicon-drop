from rest_framework import serializers
from django.utils import timezone
from drop.models import Drop
from api.v1.product.serializers import ProductSerializer


class DropSerializer(serializers.ModelSerializer):
    days_left = serializers.SerializerMethodField()
    starts_in = serializers.SerializerMethodField()

    class Meta:
        model = Drop
        fields = (
            "id",
            "slug",
            "name",
            "status",
            "start_time",
            "end_time",
            "days_left",
            "starts_in",
            "is_active",
        )

    def get_days_left(self, obj):
        now = timezone.now()

        if now >= obj.end_time:
            return 0

        return (obj.end_time.date() - now.date()).days
    
    def get_starts_in(self, obj):
        now = timezone.now()

        if now >= obj.start_time:
            return 0

        return (obj.start_time.date() - now.date()).days



class DropDetailSerializer(serializers.ModelSerializer):
    days_left = serializers.SerializerMethodField()
    starts_in = serializers.SerializerMethodField()
    products = serializers.SerializerMethodField()

    class Meta:
        model = Drop
        fields = (
            "id",
            "slug",
            "name",
            "status",
            "start_time",
            "end_time",
            "days_left",
            "starts_in",
            "is_active",
            "products",
        )

    def get_days_left(self, obj):
        now = timezone.now()
        if now >= obj.end_time:
            return 0
        return (obj.end_time.date() - now.date()).days
    
    def get_starts_in(self, obj):
        now = timezone.now()

        if now >= obj.start_time:
            return 0

        return (obj.start_time.date() - now.date()).days

    def get_products(self, obj):
        products = obj.products.filter(is_active=True)[:4]
        return ProductSerializer(products, many=True,context=self.context   ).data
