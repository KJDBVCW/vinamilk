from django.db import models
from django.conf import settings

class RewardAccount(models.Model):
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE
    )

    points = models.IntegerField(default=0)

    tier = models.CharField(
        max_length=20,
        default="Bronze"
    )

    def __str__(self):
        return self.user.username
class RewardPoint(models.Model):
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE
    )

    points = models.IntegerField(default=0)

    def __str__(self):
        return f"{self.user.username} - {self.points}"


class RewardTransaction(models.Model):
    TYPE_CHOICES = (
        ("earn", "Earn"),
        ("redeem", "Redeem"),
    )

    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE
    )

    transaction_type = models.CharField(
        max_length=10,
        choices=TYPE_CHOICES
    )

    description = models.CharField(max_length=255)

    points = models.IntegerField()

    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]


class Voucher(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField()
    cost = models.IntegerField()

    def __str__(self):
        return self.title


class Gift(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField()
    cost = models.IntegerField()

    def __str__(self):
        return self.title