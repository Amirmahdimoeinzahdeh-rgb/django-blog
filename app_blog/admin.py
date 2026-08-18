from django.contrib import admin

# Register your models here.
from app_blog.models import post


class postAdmin(admin.ModelAdmin):
    date_hierarchy="created_date"
    empty_value_display='-empty-'
    list_display=('title','published_date','count_view','created_date','update_date','status')
    list_filter=('status',)
    search_fields=['title','context']

admin.site.register(post,postAdmin)