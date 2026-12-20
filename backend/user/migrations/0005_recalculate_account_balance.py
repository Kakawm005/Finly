from decimal import Decimal

from django.db import migrations
from django.db.models import Case, DecimalField, F, Sum, When


def recalculate_balances(apps, schema_editor):
    Account = apps.get_model("user", "Account")
    Transaction = apps.get_model("user", "Transaction")
    database = schema_editor.connection.alias
    totals = dict(
        Transaction.objects.using(database).values("account_id").annotate(
            total=Sum(Case(
                When(category__type="RE", then=F("value")),
                default=-F("value"),
                output_field=DecimalField(max_digits=20, decimal_places=2),
            ))
        ).values_list("account_id", "total")
    )
    for account in Account.objects.using(database).all().iterator():
        Account.objects.using(database).filter(pk=account.pk).update(
            total_balance=totals.get(account.pk, Decimal("0.00"))
        )


class Migration(migrations.Migration):
    dependencies = [("user", "0004_alter_transaction_date_time_create")]
    operations = [migrations.RunPython(recalculate_balances, migrations.RunPython.noop)]
