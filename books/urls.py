from django.urls import path
from .views import BookListCreateView, BookDetailView, RegisterView

urlpatterns = [
    path('books/', BookListCreateView.as_view()),
    path('books/<int:pk>/', BookDetailView.as_view()),
    path('register/', RegisterView.as_view()),
]