from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.permissions import AllowAny, IsAuthenticated
from rest_framework_simplejwt.tokens import RefreshToken
from rest_framework_simplejwt.exceptions import TokenError
from django.contrib.auth import authenticate
from django.contrib.auth.models import User
from rest_framework import generics
from rest_framework.permissions import AllowAny, IsAdminUser, IsAuthenticated
from .serializers import *
from .models import *


class RegisterAPIView(APIView):
    permission_classes = [AllowAny]
    serializer_class = RegisterSerializer

    def post(self, request):
        username = request.data.get('username')
        email = request.data.get('email')
        password = request.data.get('password')
        password2 = request.data.get('password2')
        if not username or not password or not password2:
            return Response({'message': 'Fill all the fields'}, status=status.HTTP_400_BAD_REQUEST)
        if password != password2:
            return Response({'message': 'Passwords do not match'}, status=status.HTTP_400_BAD_REQUEST)
        if User.objects.filter(username=username).exists():
            return Response({'message': 'This username is taken'}, status=status.HTTP_400_BAD_REQUEST)
        user = User.objects.create_user(username=username, email=email, password=password)
        return Response({'message': 'User created', 'id': user.id, 'username': user.username}, status=status.HTTP_201_CREATED)






class LoginAPIView(APIView):
    permission_classes = [AllowAny]
    serializer_class = LoginSerializer

    def post(self, request):
        username = request.data.get('username')
        password = request.data.get('password')
        if not username or not password:
            return Response({'message': 'Fill all the fields'}, status=status.HTTP_400_BAD_REQUEST)
        user = authenticate(request, username=username, password=password)
        if user is None:
            return Response({'message': 'Wrong username or password'}, status=status.HTTP_400_BAD_REQUEST)
        refresh = RefreshToken.for_user(user)
        return Response({'access': str(refresh.access_token), 'refresh': str(refresh)}, status=status.HTTP_200_OK)






class LogoutAPIView(APIView):
    permission_classes = [IsAuthenticated]
    serializer_class = LogoutSerializer

    def post(self, request):
        refresh = request.data.get('refresh')
        if not refresh:
            return Response({'message': 'Fill all the fields'}, status=status.HTTP_400_BAD_REQUEST)
        try:
            token = RefreshToken(refresh)
            token.blacklist()
        except TokenError:
            return Response({'message': 'Invalid token'}, status=status.HTTP_400_BAD_REQUEST)
        return Response({'message': 'Logged out'}, status=status.HTTP_200_OK)




class GanreAPIView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Ganre.objects.all()
    serializer_class = GanreSerializer


    def get_permissions(self):
        if self.request.method == 'GET':
            return [IsAuthenticated()]
        return [IsAdminUser()]



class AuthorsAPIView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Authors.objects.all()
    serializer_class = AuthorsSerializer


    def get_permissions(self):
        if self.request.method == 'GET':
            return [IsAuthenticated()]
        return [IsAdminUser()]




class BookReadAPIView(APIView):
    permission_classes = [IsAuthenticated, IsAdminUser]

    def get(self, request):
        book = Book.objects.all()
        serializer = BookSerializer(book, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)


class BookCreateAPIView(APIView):
    permission_classes = [IsAuthenticated, IsAdminUser]

    def post(self, request):
        serializer = BookSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)



class BookUpdateDelete(APIView):
    permission_classes = [IsAdminUser, IsAuthenticated]
    def put(self, request, id):
        book = Book.objects.filter(id=id)
        if not book:
            return Response({'error': 'Book not found'}, status=status.HTTP_400_BAD_REQUEST)
        serializer = BookSerializer(book, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    def delete(self, request, id):
        book = Book.objects.filter(id=id).exists()
        if not book:
            return Response({'error': 'Book not found'}, status=status.HTTP_400_BAD_REQUEST)
        book.delete()
        return Response({'message': 'Book deleted'}, status=status.HTTP_200_OK)




class BookingCreateReadAPIView(APIView):
    permission_classes = [IsAuthenticated]
    serializer_class = BookingSerializer

    def get(self, request):
        bookings = Booking.objects.filter(user=request.user)
        serializer = BookingSerializer(bookings, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)

    def post(self, request):
        serializer = BookingSerializer(data=request.data)
        if serializer.is_valid():
            book = serializer.validated_data['book']
            booking_status = serializer.validated_data['booking_status']
            start_date = serializer.validated_data.get('start_date')
            end_date = serializer.validated_data.get('end_date')
            if not book.is_available:
                return Response({'message': 'Book is not available'}, status=status.HTTP_400_BAD_REQUEST)
            if booking_status == 'rent':
                if not start_date or not end_date:
                    return Response({'message': 'Fill start date and end date for rent'}, status=status.HTTP_400_BAD_REQUEST)
                if end_date <= start_date:
                    return Response({'message': 'End date must be after start date'}, status=status.HTTP_400_BAD_REQUEST)
                days = (end_date - start_date).days
                total_price = round(days * book.final_price() * 5 / 100, 2)
                serializer.save(user=request.user, total_price=total_price)
            else:
                total_price = book.final_price()
                serializer.save(user=request.user, total_price=total_price, start_date=None, end_date=None)
            book.is_available = False
            book.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)



    
        
    



    





