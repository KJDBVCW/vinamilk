from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response

from .models import RewardAccount
from .serializers import RewardSerializer


@api_view(["GET"])
@permission_classes([IsAuthenticated])
def reward_dashboard(request):
    reward, created = RewardAccount.objects.get_or_create(
        user=request.user
    )

    serializer = RewardSerializer(reward)

    return Response(serializer.data)