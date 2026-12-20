from decimal import Decimal

from django.contrib.auth.models import User
from django.test import TestCase
from rest_framework.test import APIClient

from user.models import Account, Category, Transaction


class TransactionBalanceTests(TestCase):
    def setUp(self):
        self.account = Account.objects.create(user=User.objects.create_user(username="test"))
        self.income = Category.objects.create(account=self.account, name="Salário", type="RE")
        self.expense = Category.objects.create(account=self.account, name="Mercado", type="DE")

    def assert_balance(self, expected, account=None):
        account = account or self.account
        account.refresh_from_db()
        self.assertEqual(account.total_balance, Decimal(expected))

    def test_create_edit_delete(self):
        income = Transaction.objects.create(account=self.account, category=self.income, value="100.50")
        expense = Transaction.objects.create(account=self.account, category=self.expense, value="20.25")
        self.assert_balance("80.25")
        expense.value = Decimal("30.25")
        expense.save(update_fields=["value"])
        self.assert_balance("70.25")
        expense.category = self.income
        expense.save(update_fields=["category"])
        self.assert_balance("130.75")
        Transaction.objects.filter(pk=income.pk).delete()
        self.assert_balance("30.25")
        expense.delete()
        self.assert_balance("0.00")

    def test_move_between_accounts(self):
        other = Account.objects.create(user=User.objects.create_user(username="other"))
        entry = Transaction.objects.create(account=self.account, category=self.expense, value="12.34")
        entry.account = other
        entry.save()
        self.assert_balance("0.00")
        self.assert_balance("-12.34", other)

    def test_api_create_update_delete(self):
        client = APIClient()
        response = client.post(f"/releases/{self.account.pk}/", {
            "account": self.account.pk, "category": self.income.pk, "value": "50.00",
        }, format="json")
        self.assertEqual(response.status_code, 201)
        self.assert_balance("50.00")
        url = f"/transactions/{response.data['id']}/"
        response = client.patch(url, {"category": self.expense.pk, "value": "15.00"}, format="json")
        self.assertEqual(response.status_code, 200)
        self.assert_balance("-15.00")
        self.assertEqual(client.delete(url).status_code, 204)
        self.assert_balance("0.00")
