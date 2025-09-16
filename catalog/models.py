

# Create your models here.
from django.db import models
from django.urls import reverse
# Create your models here.
class bank_model(models.Model):
    id=models.AutoField(primary_key=True)
    name=models.CharField(max_length=300)
    isin=models.CharField(max_length=300,default=0)
    year=models.IntegerField(default=0)
    Equity_Share_Capital=models.IntegerField(default=0)
    TOTAL_SHARE_CAPITAL=models.IntegerField(default=0)
    Revaluation_Reserve=models.IntegerField(default=0)
    Reserves_and_Surplus=models.IntegerField(default=0)
    Total_Reserves_and_Surplus=models.IntegerField(default=0)
    TOTAL_SHAREHOLDERS_FUNDS=models.IntegerField(default=0)
    Deposits=models.IntegerField(default=0)
    Borrowings=models.IntegerField(default=0)
    Other_Liabilities_and_Provisions=models.IntegerField(default=0)
    TOTAL_CAPITAL_AND_LIABILITIES=models.IntegerField(default=0)
    Cash_and_Balances_with_Reserve_Bank_of_India=models.IntegerField(default=0)
    Balances_with_Banks_Money_at_Call_and_Short_Notice=models.IntegerField(default=0)
    Investments=models.IntegerField(default=0)
    Advances=models.IntegerField(default=0)
    Fixed_Assets=models.IntegerField(default=0)
    Other_Assets=models.IntegerField(default=0)
    Suspense_Account=models.IntegerField(default=0)
    TOTAL_ASSETS=models.IntegerField(default=0)
    Number_of_Branches=models.IntegerField(default=0)
    Number_of_Employees=models.IntegerField(default=0)
    Capital_Adequacy_Ratios=models.IntegerField(default=0)
    Tier_1=models.IntegerField(default=0)
    Tier_2=models.IntegerField(default=0)
    Gross_NPA=models.IntegerField(default=0)
    Net_NPA=models.IntegerField(default=0)
    Net_Profit_Or_Loss_for_The_Year=models.IntegerField(default=0)
    Total_Income=models.IntegerField(default=0)
    Total_Operating_Expenses=models.IntegerField(default=0)
    
    def __str__(self):
        return f"""{self.name} 
                , {self.isin} 
                , {self.Equity_Share_Capital} 
                , {self.TOTAL_SHARE_CAPITAL} 
                , {self.Revaluation_Reserve} 
                , {self.Reserves_and_Surplus} 
                , {self.TOTAL_SHAREHOLDERS_FUNDS} 
                , {self.Deposits} 
                , {self.Borrowings} 
                , {self.Other_Liabilities_and_Provisions} 
                , {self.TOTAL_CAPITAL_AND_LIABILITIES} 
                , {self.Cash_and_Balances_with_Reserve_Bank_of_India} 
                , {self.Balances_with_Banks_Money_at_Call_and_Short_Notice} 
                , {self.Investments} 
                , {self.Advances} 
                , {self.Fixed_Assets} 
                , {self.Other_Assets} 
                , {self.Suspense_Account} 
                , {self.TOTAL_ASSETS} 
                , {self.Number_of_Branches} 
                , {self.Number_of_Employees} 
                , {self.Capital_Adequacy_Ratios} 
                , {self.Tier_1} 
                , {self.Tier_2} 
                , {self.Gross_NPA} 
                , {self.Net_NPA} 
                , {self.Net_Profit_Or_Loss_for_The_Year}
                , {self.Total_Income} 
                , {self.Total_Operating_Expenses}"""
    def get_absolute_url(self):
        return reverse("bank_detail", kwargs={"pk": self.pk})

class bank_details(models.Model):
     isin=models.ForeignKey(bank_model,on_delete=models.CASCADE)
    
    

    
class bank_score(models.Model):
    isin=models.CharField(max_length=300,default=0)
    z_score=models.FloatField()
    year=models.IntegerField()
    def get_absolute_url(self):
        return reverse("score_detail", kwargs={"pk": self.pk})
    class Meta:
        unique_together=('isin','year')
    def __str__(self):
        return f"""{self.isin},
                , {self.z_score}
                , {self.year}
                """