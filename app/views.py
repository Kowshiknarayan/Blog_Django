from django.shortcuts import render
from app.forms import MovieForm, CommentForm
from app.models import MovieModel, CommentModel
from django.http import HttpResponse

# after the login page creation
from django.contrib.auth.decorators import login_required

def HomeView(request):
    data=MovieModel.objects.all()
    return render(request,'index.html',context={'data':data})

def AddMovieView(request):
    if request.method == 'POST':
        form=MovieForm(request.POST,request.FILES)
        if form.is_valid():
            form.save()
            return HttpResponse('<h1> Movie Review Submitted Successfully </h1>')
        else:
            return render(request,'addmovie.html',context={'form':form})
    form=MovieForm()
    return render(request,'addmovie.html',context={'form':form}) 

@login_required(login_url='/login/')
def MovieView(request,id):
    data=MovieModel.objects.get(id=id)
    comments=CommentModel.objects.filter(movie=id)
    if request.method == 'POST':
        form = CommentForm(request.POST)
        if form.is_valid():
            form.save()
        else:
            return render(request,'movie.html',context={'form':form,'data':data,'comments':comments})
    form=CommentForm(initial={'movie':id})
    context={'data':data,'form':form,'comments':comments}
    return render(request,'movie.html',context=context)