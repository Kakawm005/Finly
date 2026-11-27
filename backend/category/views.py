from rest_framework.generics import RetrieveUpdateDestroyAPIView, ListCreateAPIView
from .serializers import CategorySerializer
from user.models import Category
from rest_framework.response import Response

class CategoryView(ListCreateAPIView):
    serializer_class = CategorySerializer
    queryset = Category.objects.all()

    def get(self, request, *args, **kwargs):
        serializer = self.get_serializer(self.get_object())

        print(serializer.data["id"])
        categorias_despensas = Category.objects.filter(account_id=serializer.data["id"], type="DE").count()
        categorias_receitas = Category.objects.filter(account_id=serializer.data["id"], type="RE").count()

        return Response({
            "categorias_despensas" : categorias_despensas,
            "categorias_receitas": categorias_receitas,
            "total_categorias": categorias_despensas + categorias_receitas
        })
