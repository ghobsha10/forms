from django.shortcuts import render
from .models import Login
from .forms import LoginForm

# Create your views here.
x={'name' : "ali",'age': 21}
def index(request):
    return render(request, 'webs/index.html',x)

def form(request):
    if request.method == 'POST':
        form = LoginForm(request.POST)
        if form.is_valid():
            form.save()
            return render(request, 'form.html', {'message': 'Data saved successfully!', 'lf': LoginForm()})
    else:
        form = LoginForm()
    
    return render(request, 'form.html', {'lf': form})
    
    # Alternative approach (commented out):
    # LoginForm(request.POST).save()  # This tries to save on every request, even GET!
    # return render(request, 'form.html', {'message': 'Data saved successfully!', 'lf': LoginForm()})
