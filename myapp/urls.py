"""smartpolicyyy URL Configuration

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/3.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path

from myapp import views

urlpatterns = [
    path('',views.login,name='login'),
    path('view_officer',views.view_officer,name='view_officer'),
    path('view_officer_search',views.view_officer_search,name='view_officer_search'),
    path('login_post',views.login_post,name='login_post'),
    path('admin_home',views.admin_home,name='admin_home'),
    path('officer_home',views.officer_home,name='officer_home'),
    path('add_officer_post', views.add_officer_post, name='add_officer_post'),

    path('add_officer',views.add_officer,name='add_officer'),
    path('edit_officer/<id>',views.edit_officer,name='edit_officer'),
    path('edit_officer_post', views.edit_officer_post, name='edit_officer_post'),
    path('delete_officer/<id>',views.delete_officer,name='delete_officer'),
    path('view_complaints',views.view_complaints,name='view_complaints'),
    path('view_complaints_search',views.view_complaints_search,name='view_complaints_search'),
    path('assign_work/<id>',views.assign_work,name='assign_work'),
    path('assign_work_post',views.assign_work_post,name='assign_work_post'),
    path('view_daily_report',views.view_daily_report,name='view_daily_report'),
    path('view_daily_report_search',views.view_daily_report_search,name='view_daily_report_search'),
    path('view_feedback',views.view_feedback,name='view_feedback'),
    path('view_feedback_search',views.view_feedback_search,name='view_feedback_search'),
    path('view_users',views.view_users,name='view_users'),
    path('view_users_search',views.view_users_search,name='view_users_search'),
    path('view_work',views.view_work,name='view_work'),
    path('view_cases',views.view_cases,name='view_cases'),
    path('view_officerscaseassidn/<id>',views.view_officerscaseassidn,name='view_officerscaseassidn'),
    # path('admin_view_officer_previous_work/<id>',views.admin_view_officer_previous_work,name='admin_view_officer_previous_work'),
    path('admin_view_officer_previous_work/<int:id>/', views.admin_view_officer_previous_work,name='admin_view_officer_previous_work'),

    path('ad_assign/<oid>',views.ad_assign,name='ad_assign'),
    path('update_status/<id>',views.update_status,name='update_status'),
    path('manage_daily_report',views.manage_daily_report,name='manage_daily_report'),
    path('add_daily_report',views.add_daily_report,name='add_daily_report'),
    path('add_daily_report_post',views.add_daily_report_post,name='add_daily_report_post'),
    path('edit_daily_report/<id>',views.edit_daily_report,name='edit_daily_report'),
    path('edit_daily_report_post',views.edit_daily_report_post,name='edit_daily_report_post'),
    path('delete_daily_report/<id>',views.delete_daily_report,name='delete_daily_report'),
    path('view_complaints_and_send_reply',views.view_complaints_and_send_reply,name='view_complaints_and_send_reply'),
    path('send_reply/<id>',views.send_reply,name='send_reply'),
    path('send_reply_post',views.send_reply_post,name='send_reply_post'),
    path('view_report',views.view_report,name='view_report'),
    path('view_report_search',views.view_report_search,name='view_report_search'),
    path('logout',views.logout,name='logout'),
    path('user_registration',views.user_registration,name='user_registration'),
    path('/logincode',views.logincode,name='logincode'),
    path('/send_feedback',views.send_feedback,name='send_feedback'),
    path('send_complaint',views.send_complaint,name='send_complaint'),
    path('view_reply',views.view_reply,name='view_reply'),
    path('/view_officers',views.view_officers,name='view_officers'),
    path('User_viewchat',views.User_viewchat,name='User_viewchat'),
    path('User_sendchat',views.User_sendchat,name='User_sendchat'),
    path('send_case',views.send_case,name='send_case'),
    path('/userprofile',views.userprofile,name='userprofile'),
    path('/update_profile',views.update_profile,name='update_profile'),
    path('view_case',views.view_case,name='view_case'),
    path('send_report',views.send_report,name='send_report'),




path('chatwithuser', views.chatwithuser, name='chatwithuser'),
path('chatview', views.chatview, name='chatview'),
path('coun_msg/<int:id>', views.coun_msg, name='coun_msg'),
path('coun_insert_chat/<str:msg>/<int:id>', views.coun_insert_chat, name='coun_insert_chat'),
]
