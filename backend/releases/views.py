from rest_framework.generics import ListCreateAPIView, RetrieveUpdateDestroyAPIView
from releases.serializers import ReleasesSerializer
from user.models import Transaction
from rest_framework.response import Response
from django.utils import timezone


class ReleaseDetailView(RetrieveUpdateDestroyAPIView):
    serializer_class = ReleasesSerializer
    queryset = Transaction.objects.all()

class ReleasesView(ListCreateAPIView):
    serializer_class = ReleasesSerializer
    queryset = Transaction.objects.all()

    def get(self, request, *args, **kwargs):
        #pega os dados da tabela usada no serializer no caso na tabela de transações
        serializer = self.get_serializer(self.get_object())

        #pega o ano e o mês atual para retornar exatamente as despesas e receitas do mês atual para o usuario
        ano = timezone.localtime().year
        mes = timezone.localtime().month

        #faz o select das transações atuais do mes atual
        valor_transacoes = Transaction.objects.filter(account_id=serializer.data["id"],
                                                date_time_create__year=ano,
                                                date_time_create__month=mes)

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
        print(pesquisa)
        tipo_transacao = request.query_params.get("releases-type", "")
        print(tipo_transacao)
        if request.query_params.get("period", "") == "month":
            print("Mes")
            ano = timezone.localtime().year
            mes = timezone.localtime().month
        elif request.query_params.get("period", "") == "previous":
            print("Mes anterior")
            ano = timezone.localtime().year
            mes = timezone.localtime().month - 1
        elif request.query_params.get("period", "") == "90days":
            print("Ultimos 90 dias")
            pass
        #status = request.query_params.get("status", "")

        print(mes)
        print(ano)
        if pesquisa:
            print("Deu certo")
            transacoes = Transaction.objects.filter(account_id=serializer.data["id"],
                                                    date_time_create__month=mes,
                                                    date_time_create__year=ano,
                                                    category_id__name=pesquisa,
                                                    category_id__type=tipo_transacao,
                                                    ).order_by("date_time_create")
            
        else:
            print("Não deu certo")
            transacoes = Transaction.objects.filter(account_id=serializer.data["id"],
                                                    date_time_create__year=ano,
                                                    date_time_create__month=mes).order_by("date_time_create")


        for transacao in transacoes:
            print(f"nome: {transacao.category.name}, value: {transacao.value}")
            receitas_despesas["transactions"].append({'name': transacao.category.name ,'value': transacao.value, 'datetime': transacao.date_time_create})


        return Response({
            'lancamentos': receitas_despesas
        })
