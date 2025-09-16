from django.urls import path
from . import views 



urlpatterns=[
    path("",views.index,name="index"),
    path("create_bank/",views.BankCreate.as_view(),name="create_bank"),
    path("create_score/",views.ScoreCreate.as_view(),name="create_score"),
    path("score/<int:pk>/",views.ScoreDetails.as_view(),name="score_detail"),
    path("bank/<int:pk>/",views.BankDetails.as_view(),name="bank_detail"),
    path('enter_isin/', views.enter_isin, name='enter_isin'),
    path('enter_graph/', views.enter_graph, name='enter_graph'),
    path('calculate_z_score/', views.calculate_z_score, name='calculate_z_score'),
    path("signup/",views.SignUpView.as_view(),name="signup")
]