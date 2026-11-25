from rest_framework.generics import RetrieveUpdateDestroyAPIView, ListCreateAPIView
from releases.serializers import ReleasesSerializer
from user.models import Transaction
from django.utils import timezone
from rest_framework.response import Response

class ReleasesView(ListCreateAPIView):
    serializer_class = ReleasesSerializer
    queryset = Transaction.objects.all()

    def get(self, request, *args, **kwargs):
        serializer = self.get_serializer(self.get_object())

        ano_atual = timezone.localdate().year
        mes_atual = timezone.localdate().month
        
        transacoes = Transaction.objects.filter(account_id=serializer.data["id"],
                                                date_time_create__year=ano_atual,
                                                date_time_create__month=mes_atual)

        receitas_despesas = {}
        receitas_despesas["movement"] = {"total_expenses" : 0, "total_despenses": 0}
        receitas_despesas["transactions"] = {}

        for transacao in transacoes:

            receitas_despesas["transactions"] = {'name': transacao.category.name ,'value': transacao.value, 'datetime': transacao.date_time_create}

            if transacao.category.type == "RE":
                receitas_despesas["movement"]["total_expenses"] += transacao.value
            elif transacao.category.type == "DE":
                receitas_despesas["movement"]["total_despenses"] += transacao.value

        return Response({
            'lancamentos': receitas_despesas
        })