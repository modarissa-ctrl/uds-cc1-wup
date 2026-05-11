from django.contrib import admin
from .models import Question, Choice, UserVote

admin.site.register(Question)
admin.site.register(Choice)
admin.site.register(UserVote)