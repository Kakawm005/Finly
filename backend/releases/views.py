from rest_framework.generics import RetrieveUpdateDestroyAPIView, ListCreateAPIView
from releases.serializers import ReleasesSerializer
from user.models import Transaction
from django.utils import timezone
from rest_framework.response import Response
from datetime import datetime

class ReleasesView(ListCreateAPIView):
    serializer_class = ReleasesSerializer
    queryset = Transaction.objects.all()

    def get(self, request, *args, **kwargs):
        #pega os dados da tabela usada no serializer no caso na tabela de transações
        serializer = self.get_serializer(self.get_object())

        #pega o ano e o mês atual para retornar exatamente as despesas e receitas do mês atual para o usuario
        ano_atual = timezone.localdate().year
        mes_atual = timezone.localdate().month

        #faz o select das transações atuais do mes atual
        valor_transacoes = Transaction.objects.filter(account_id=serializer.data["id"],
                                                date_time_create__year=ano_atual,
                                                date_time_create__month=mes_atual)

        #cria dicionario receita e despesas
        receitas_despesas = {}
        receitas_despesas["movement"] = {"total_expenses" : 0, "total_despenses": 0}
        receitas_despesas["transactions"] = []

        for transacao in valor_transacoes:

            if transacao.category.type == "RE":
                receitas_despesas["movement"]["total_expenses"] += transacao.value
            elif transacao.category.type == "DE":
                receitas_despesas["movement"]["total_despenses"] += transacao.value

        #select para filtros do usuario
        pesquisa = request.query_params.get("search", "")
        tipo_transacao = request.query_params.get("releases-type", "")
        periodo = request.query_params.get("period", "")

        #status = request.query_params.get("status", "")

        if pesquisa:
            print("Deu certo")
            transacoes = Transaction.objects.filter(account_id=serializer.data["id"],
                                                    date_time_create__date__range=periodo,
                                                    category_id__name=pesquisa,
                                                    category_id__type=tipo_transacao,
                                                    ).order_by("date_time_create")
        else:
            print("Não deu certo")
            transacoes = Transaction.objects.filter(account_id=serializer.data["id"],
                                                    date_time_create__year=ano_atual,
                                                    date_time_create__month=mes_atual).order_by("date_time_create")


        for transacao in transacoes:
            print(f"nome: {transacao.category.name}, value: {transacao.value}")
            receitas_despesas["transactions"].append({'name': transacao.category.name ,'value': transacao.value, 'datetime': transacao.date_time_create})


        return Response({
            'lancamentos': receitas_despesas
        })