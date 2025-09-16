
from django import forms

class ZScoreCalculatorForm(forms.Form):
    other_assets = forms.FloatField(label="other Assets")
    cash_and_bank_balance = forms.FloatField(label="cash and bank balance")
    investments = forms.FloatField(label="investments")
    other_liabilities = forms.FloatField(label="other Liabilities")
    total_assets = forms.FloatField(label="Total Assets")
    total_reserves_and_surplus = forms.FloatField(label="total reserves and surplus")
    total_income = forms.FloatField(label="total income")
    total_operating_expenses = forms.FloatField(label="Total Operating Expenses")
    total_shareholder_funds = forms.FloatField(label="Total Shareholder Funds")
    total_capital_and_liabilities = forms.FloatField(label="Total Capital and Liabilities")