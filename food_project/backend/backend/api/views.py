frofrom rest_framework.decorators import api_view
from rest_framework.response import Response
from .models import User, Food
from .serializers import FoodSerializer

@api_view(['POST'])
def register(request):
    return Response({"msg": "register working"})

@api_view(['POST'])
def login(request):
    return Response({"msg": "login working"})

@api_view(['POST'])
def add_food(request):
    return Response({"msg": "add food working"})

@api_view(['GET'])
def get_food(request):
    return Response([])

@api_view(['POST'])
def pickup(request):
    return Response({"msg": "pickup working"})