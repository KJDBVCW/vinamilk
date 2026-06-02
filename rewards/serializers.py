from rest_framework import serializers
from .models import RewardAccount, RewardTransaction


class RewardTransactionSerializer(serializers.ModelSerializer):
    class Meta:
        model = RewardTransaction
        fields = "__all__"


class RewardSerializer(serializers.ModelSerializer):
    history = serializers.SerializerMethodField()

    class Meta:
        model = RewardAccount
        fields = [
            "points",
            "history"
        ]

    def get_history(self, obj):
        transactions = RewardTransaction.objects.filter(
            user=obj.user
        )

        return RewardTransactionSerializer(
            transactions,
            many=True
        ).data