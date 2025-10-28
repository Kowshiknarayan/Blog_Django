from django.contrib import admin
from app.models import MovieModel, CommentModel

class CommentAdmin(admin.ModelAdmin):
    list_display=['user','comment','comment_date','user_rating','movie']

class MovieAdmin(admin.ModelAdmin):
    list_display=['title','released_on']

admin.site.register(MovieModel, MovieAdmin)
admin.site.register(CommentModel,CommentAdmin)