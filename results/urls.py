from django.urls import path
from . import views

urlpatterns = [
    path('add/', views.add_marks, name='add_marks'),
    path('<int:pk>/edit/', views.update_marks, name='update_marks'),
    path('list/', views.marks_list, name='marks_list'),
    path('my-results/', views.student_results, name='student_results'),
    path('report-card/<int:student_id>/', views.generate_report_pdf, name='generate_report_pdf'),
]
