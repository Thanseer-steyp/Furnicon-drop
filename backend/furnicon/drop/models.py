from django.db import models
from django.utils import timezone
from django.utils.text import slugify


class Drop(models.Model):
    STATUS_CHOICES = (
        ('upcoming', 'Upcoming'),
        ('live', 'Live'),
        ('ended', 'Ended'),
    )

    name = models.CharField(max_length=100)
    slug = models.SlugField(unique=True, blank=True, null=True)

    start_time = models.DateTimeField()
    end_time = models.DateTimeField()

    status = models.CharField(
        max_length=10,
        choices=STATUS_CHOICES,
        default='upcoming'
    )

    is_active = models.BooleanField(default=True)

    def save(self, *args, **kwargs):
        now = timezone.now()

        # update status
        if self.start_time <= now <= self.end_time:
            self.status = 'live'
        elif now > self.end_time:
            self.status = 'ended'
        else:
            self.status = 'upcoming'

        # generate slug
        if not self.slug:
            base_slug = slugify(self.name)
            slug = base_slug
            count = 1

            while Drop.objects.filter(slug=slug).exclude(pk=self.pk).exists():
                slug = f"{base_slug}-{count}"
                count += 1

            self.slug = slug

        super().save(*args, **kwargs)

    def __str__(self):
        return self.name
