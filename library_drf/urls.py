from django.urls import path
from rest_framework_simplejwt.views import TokenRefreshView
from .views import *
from drf_spectacular.views import SpectacularAPIView, SpectacularSwaggerView

urlpatterns = [
    path('registration/', RegisterAPIView.as_view(), name='registration'),
    path('login/', LoginAPIView.as_view(), name='login'),
    path('logout/', LogoutAPIView.as_view(), name='logout'),
    path('token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
    path('ganre/<int:pk>/', GanreAPIView.as_view(), name='ganre'),
    path('authors/<int:pk>/', AuthorsAPIView.as_view(), name='authors'),
    path('books/', BookReadAPIView.as_view(), name='books'),
    path('books/create/', BookCreateAPIView.as_view(), name='book_create'),
    path('books/<int:id>/', BookUpdateDelete.as_view(), name='book_update_delete'),
    path('booking/', BookingCreateReadAPIView.as_view(), name='booking'),
]