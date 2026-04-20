from urllib import request

from django.contrib.auth import get_user_model
User = get_user_model()
from rest_framework.generics import ListAPIView
from rest_framework.decorators import api_view, permission_classes
from .models import Issue, UserRole
from django.http import JsonResponse
from .serializers import IssueSerializer, UserRoleSerializer
from .permissions import IsAdmin, IsUser
from rest_framework.permissions import AllowAny
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
# from .throttles import AdminThrottle
from rest_framework.decorators import throttle_classes
from rest_framework.throttling import ScopedRateThrottle
# Create your views here.

@api_view(['POST'])
@permission_classes([AllowAny])
def register_api(request):

    serializer = UserRoleSerializer(data=request.data)

    if serializer.is_valid():
        user = serializer.save()

        if user.role == 'admin':
            user.is_staff = True
            user.is_superuser = True
        else:
            user.is_staff = False

        user.set_password(request.data['password'])
        user.save()

        return JsonResponse(serializer.data, status=201)

    return JsonResponse(serializer.errors, status=400)


class AdminThrottle(ScopedRateThrottle):
    def allow_request(self, request, view):
        print(request.user.role)
        if request.user.role=="admin":
            view.throttle_scope = 'premium'
        else:
            view.throttle_scope = 'free'
        return super().allow_request(request, view)
    
@api_view(['GET','POST'])
@permission_classes([IsAuthenticated])
@throttle_classes([AdminThrottle])
def create_issue(request):
    if request.method == 'POST':
        serializer = IssueSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return JsonResponse(serializer.data, status=201)
        return JsonResponse(serializer.errors, status=400)
    elif request.method == 'GET':
        issues = Issue.objects.all()
        serializer = IssueSerializer(issues, many=True)
        return JsonResponse({"issues":serializer.data})
    
class IssueListView(ListAPIView):
    permission_classes = ([IsAdmin])
    queryset = Issue.objects.all()
    serializer_class = IssueSerializer

# @permission_classes([IsAdmin])
def issue_detail(request, pk):
    try:
        issue = Issue.objects.get(pk=pk)
    except Issue.DoesNotExist:
        return JsonResponse({'error': 'Issue not found.'}, status=404)

    if request.method == 'GET':
        serializer = IssueSerializer(issue)
        return JsonResponse({"issue":serializer.data})

    elif request.method == 'PUT':
        serializer = IssueSerializer(issue, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return JsonResponse(serializer.data)
        return JsonResponse(serializer.errors, status=400)



