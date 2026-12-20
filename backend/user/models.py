from django.db import models
from django.db import transaction as database_transaction
from django.db.models import F
from django.db.models.signals import pre_delete
from django.dispatch import receiver
from django.utils import timezone
from decimal import Decimal

from django.contrib.auth.models import User


class Account(models.Model):
    user = models.OneToOneField(
        User,
        on_delete=models.CASCADE
    )
    total_balance = models.DecimalField(default=0.00, max_digits=12, decimal_places=2)
    create_account = models.DateField(auto_now_add=True)
    is_active = models.BooleanField(default=True)

    def __str__(self): 
        return self.user.username


class Category(models.Model):

    class Type(models.TextChoices):
        RECEITA = "RE", "Receita"
        DESPESA = "DE", "Despesa"

    account = models.ForeignKey(
        Account,
        on_delete=models.CASCADE
    )

    name = models.CharField(max_length=100)
    type = models.CharField(max_length=2, choices=Type.choices)
    description = models.TextField(max_length=300, blank=True, null=True)
    status = models.BooleanField(default=True)
    #icone = 
    #color =

    def __str__(self):
        return self.name


class Transaction(models.Model):
    account = models.ForeignKey(
        Account,
        on_delete=models.CASCADE
    )
    category = models.ForeignKey(
        Category, 
        on_delete=models.PROTECT,
        related_name="category"
    )
    value = models.DecimalField(default=0.00, max_digits=12, decimal_places=2)
    date_time_create = models.DateTimeField(default=timezone.now)

    @staticmethod
    def balance_entry(row):
        if row is None:
            return None
        amount = row["value"]
        return row["account_id"], amount if row["category__type"] == Category.Type.RECEITA else -amount

    def save(self, *args, **kwargs):
        using = kwargs.get("using") or self._state.db or "default"
        with database_transaction.atomic(using=using):
            rows = Transaction.objects.using(using)
            fields = ("account_id", "value", "category__type")
            old = None
            if self.pk is not None:
                old = rows.select_for_update().filter(pk=self.pk).values(*fields).first()
            super().save(*args, **kwargs)
            new = rows.filter(pk=self.pk).values(*fields).first()
            changes = {}
            for row, multiplier in ((old, -1), (new, 1)):
                entry = self.balance_entry(row)
                if entry:
                    account_id, amount = entry
                    changes[account_id] = changes.get(account_id, Decimal("0")) + multiplier * amount
            for account_id, amount in changes.items():
                if amount:
                    Account.objects.using(using).filter(pk=account_id).update(total_balance=F("total_balance") + amount)

    def __str__(self):
        return f"{self.category.name} - {self.date_time_create}"


@receiver(pre_delete, sender=Transaction)
def remove_transaction_balance(sender, instance, using, **kwargs):
    row = Transaction.objects.using(using).select_for_update().filter(pk=instance.pk).values("account_id", "value", "category__type").first()
    if row:
        account_id, amount = Transaction.balance_entry(row)
        Account.objects.using(using).filter(pk=account_id).update(total_balance=F("total_balance") - amount)

class CreditCard():
    account = models.ForeignKey(
        Account,
        on_delete=models.CASCADE
    )
    bank_name = models.CharField(max_length=100)
    card_number = models.CharField(max_length=16)
