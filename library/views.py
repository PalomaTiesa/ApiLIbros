from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status

from .models import Book
from .serializers import BookSerializer


@api_view(['GET'])
def book_list(request):

    author = request.GET.get('author')

    if author:
        books = Book.objects.filter(author__icontains=author)
    else:
        books = Book.objects.all()

    serializer = BookSerializer(books, many=True)

    return Response(serializer.data)


@api_view(['GET'])
def book_detail(request, id):

    try:
        book = Book.objects.get(id=id)
    except Book.DoesNotExist:
        return Response(
            {"error": "Libro no encontrado"},
            status=status.HTTP_404_NOT_FOUND
        )

    serializer = BookSerializer(book)

    return Response(serializer.data)