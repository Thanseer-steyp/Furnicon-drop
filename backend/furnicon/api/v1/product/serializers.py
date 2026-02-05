from rest_framework import serializers
from product.models import Product, ProductVariant, ProductImage


class ProductVariantSerializer(serializers.ModelSerializer):
    class Meta:
        model = ProductVariant
        fields = ("id", "color", "size", "mrp", "price", "stock")


class ProductImageSerializer(serializers.ModelSerializer):
    class Meta:
        model = ProductImage
        fields = ("id", "image", "is_main")


class ProductSerializer(serializers.ModelSerializer):
    variants = ProductVariantSerializer(many=True, read_only=True)
    images = ProductImageSerializer(many=True, read_only=True)
    drop_name = serializers.CharField(source="drop.name", read_only=True)
    drop_slug = serializers.CharField(source="drop.slug", read_only=True)
    drop_status = serializers.CharField(source="drop.status", read_only=True)
    drop_end_time = serializers.CharField(source="drop.end_time", read_only=True)

    first_variant_stock = serializers.SerializerMethodField()
    first_variant_price = serializers.SerializerMethodField()
    first_variant_mrp = serializers.SerializerMethodField()

    main_image = serializers.SerializerMethodField()
    has_multiple_variants = serializers.SerializerMethodField()

    class Meta:
        model = Product
        fields = (
            "id",
            "name",
            "slug",
            "description",
            "main_image",
            "drop_name",
            "drop_status",
            "drop_end_time",
            "drop_slug",
            "is_active",
            "first_variant_stock",
            "first_variant_price",
            "first_variant_mrp",
            "has_multiple_variants",
            "variants",
            "images",
        )

    def get_first_variant_stock(self, obj):
        first = obj.variants.first()
        return first.stock if first else 0

    def get_first_variant_price(self, obj):
        first = obj.variants.first()
        return first.price if first else 0

    def get_first_variant_mrp(self, obj):
        first = obj.variants.first()
        return first.mrp if first else 0

    def get_has_multiple_variants(self, obj):
        return obj.variants.count() > 1

    def get_main_image(self, obj):
        request = self.context.get("request")

        main_img = obj.images.filter(is_main=True).first()
        if not main_img:
            main_img = obj.images.first()

        if main_img and main_img.image:
            if request:
                return request.build_absolute_uri(main_img.image.url)
            return main_img.image.url

        return None
