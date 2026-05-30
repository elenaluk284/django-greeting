from django.shortcuts import render, redirect
from .forms import NameForm
from .models import UserName

def index(request):
    if request.method == 'POST':
        form = NameForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('index')
    else:
        form = NameForm()
    
    last_user = UserName.objects.last()
    name_to_show = last_user.name if last_user else None
    
    return render(request, 'index.html', {
        'form': form,
        'name': name_to_show
    })
