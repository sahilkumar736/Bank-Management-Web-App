from django.http import HttpResponse, HttpResponseRedirect
from django.urls import reverse 
from django.shortcuts import render,redirect
from .models import bank_score,bank_model
from django.views.generic import CreateView,DetailView
from django.contrib.auth.mixins import LoginRequiredMixin
from django.contrib.auth.forms import UserCreationForm
from django.urls import reverse_lazy
import matplotlib.pyplot as plt
from .forms import ZScoreCalculatorForm
# Create your views here.

def index(request):
    num_banks=bank_model.objects.all().count()
    context={
        "num_banks":num_banks
    }
    
    return render(request,"catalog/index.html",context=context)

class BankCreate(LoginRequiredMixin,CreateView):
    model=bank_model
    fields= '__all__'
class BankDetails(LoginRequiredMixin,DetailView):
    model=bank_model
    
class SignUpView(CreateView):
    form_class= UserCreationForm
    success_url= reverse_lazy('login')
    template_name='catalog/signup.html'



def enter_isin(request):
    if request.method == 'POST':
        isin = request.POST.get('isin', '')
        try:
            # Filter bank_model instances with the provided ISIN
            banks_with_isin = bank_model.objects.filter(isin=isin)
            return render(request, 'catalog/show_values.html', {'show_val': banks_with_isin})
        except bank_model.DoesNotExist:
            error_message = "ISIN not found. Please enter a valid ISIN."
            return render(request, 'catalog/enter_isin.html', {'error_message': error_message})

    return render(request, 'catalog/enter_isin.html')


def enter_graph(request):
    if request.method == 'POST':
        isin = request.POST.get('isin', '')
        try:
            data = bank_score.objects.filter(isin=isin).values("year", "z_score")
            labels = [entry['year'] for entry in data]
            z_scores = [entry['z_score'] for entry in data]

            # Pass the lists to the template
            return render(request, 'catalog/graph.html', {'labels': labels, 'z_scores': z_scores})
        except bank_model.DoesNotExist:
            error_message = "ISIN not found. Please enter a valid ISIN."
            return render(request, 'catalog/graph.html', {'error_message': error_message})

    return render(request, 'catalog/enter_graph.html')


class ScoreCreate(LoginRequiredMixin,CreateView):
    model=bank_score
    fields="__all__"
    
class ScoreDetails(LoginRequiredMixin,DetailView):
    model=bank_score
# Create your views here.



def calculate_z_score(request):
    if request.method == 'POST':
        form = ZScoreCalculatorForm(request.POST)
        if form.is_valid():
            # Get input values from the form
            other_assets = form.cleaned_data['other_assets']
            cash_and_bank_balance = form.cleaned_data['cash_and_bank_balance']
            investments = form.cleaned_data['investments']
            other_liabilities = form.cleaned_data['other_liabilities']
            total_assets = form.cleaned_data['total_assets']
            total_reserves_and_surplus = form.cleaned_data['total_reserves_and_surplus']
            total_income = form.cleaned_data['total_income']
            total_operating_expenses = form.cleaned_data['total_operating_expenses']
            total_shareholder_funds = form.cleaned_data['total_shareholder_funds']
            total_capital_and_liabilities = form.cleaned_data['total_capital_and_liabilities']

            # Calculate the Z-score using the provided formula
            z_score = (
                6.56 * ((other_assets + cash_and_bank_balance + investments - other_liabilities) / total_assets) +
                3.26 * (total_reserves_and_surplus / total_assets) +
                6.72 * ((total_income - total_operating_expenses) / total_assets) +
                1.05 * (total_shareholder_funds / total_capital_and_liabilities)
            )

            return render(request, 'catalog/z_score_result.html', {'z_score': z_score})
    else:
        form = ZScoreCalculatorForm()

    return render(request, 'catalog/z_score_calculator.html', {'form': form})