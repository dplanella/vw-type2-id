from django.urls import path, re_path
from django.contrib import admin
from django.utils.translation import gettext as _
from . import views

app_name = 'mplate_decoder'
urlpatterns = [
     path('decode/', views.MplateCreate.as_view(),
          name='mplate_create'),
     re_path(r'^(?P<chassis_number_short>[0-9]{7,8})/$',
             views.MplateRetrieve.as_view(),
             name='mplate_retrieve'),
     re_path(r'^(?P<chassis_number_short>[0-9]{7,8})/update/$',
             views.MplateUpdate.as_view(),
             name='mplate_update'),
     re_path(r'^(?P<chassis_number_short>[0-9]{7,8})/delete/$',
             views.MplateDelete.as_view(),
             name='mplate_delete'),
     path('mine/', views.MplatesByUserListView.as_view(),
          name='mplate_mine'),
     path('', views.MplateIndex.as_view(),
          name='mplate_index'),
     path('about/', views.MplateAbout.as_view(),
          name='mplate_about'),
     path('search/', views.SearchResultsView.as_view(),
          name='search_results'),
     path('metrics/', views.MetricsView.as_view(),
          name='mplate_metrics'),
]

SITE_NAME = _("VW Type 2 ID")
admin.site.site_header = _("{SITE_NAME} Admin").format(SITE_NAME=SITE_NAME)
admin.site.site_title = _("{SITE_NAME} Admin Portal").format(
    SITE_NAME=SITE_NAME)
admin.site.index_title = _("Welcome to {SITE_NAME} Admin Portal").format(
    SITE_NAME=SITE_NAME)
