from django import forms
from app.models import MovieModel,CommentModel

class MovieForm(forms.ModelForm):
    class Meta:
        model=MovieModel
        fields='__all__'
        
class CommentForm(forms.ModelForm):
    class Meta:
        model=CommentModel
        fields='__all__'