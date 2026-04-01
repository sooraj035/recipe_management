from django.shortcuts import render, redirect
from django.views import View
from django.contrib  import messages
from .models import Recipe
from .forms import SignUpForm, LoginForm, RecipeForm
from django.contrib.auth import authenticate, login, logout


# Create your views here.

class Home(View):
    def get(self, request):
        return render(request, 'home.html')

class AdminHome(View):
    def get(self, request):
        return render(request, 'adminhome.html')

class CustomerHome(View):
    def get(self, request):
        return render(request, 'customerhome.html')


class Register(View):
    def get(self, request):
        forms = SignUpForm()
        return render(request, 'register.html', {'forms': forms})

    def post(self, request):
        forms = SignUpForm(request.POST)
        if forms.is_valid():
            forms.save()
        forms = SignUpForm()
        return redirect('app1:login')


class Login(View):
    def get(self, request):
        forms = LoginForm()
        return render(request, 'login.html', {'forms': forms})

    def post(self, request):
        form = LoginForm(request.POST)
        if form.is_valid():
            data = form.cleaned_data
            n = data['username']
            p = data['password']
            user = authenticate(username=n, password=p)
            if user is not None:
                login(request, user)

                if user.is_superuser:
                     login(request, user)
                     return redirect('app1:adminhome')
                else:
                       login(request, user)
                       return redirect('app1:customerhome')

            else:
                messages.error(request, 'invalid username or password')
                return render(request, 'login.html', {'forms': form})


class AddRecipe(View):
    def get(self, request):
        data = RecipeForm()
        return render(request, 'addrecipe.html', {'forms': data})

    def post(self, request):
        data = RecipeForm(request.POST,request.FILES)
        if data.is_valid():
            data.save()
            return redirect('app1:viewrecipe')
        return render(request, 'addrecipe.html', {'forms': data})


class ViewRecipe(View):
    def get(self, request):
        data = Recipe.objects.all()
        return render(request, 'viewrecipe.html', {'forms': data})

from app1.models import Review
class RecipeDetails(View):
    def get(self, request, id):
        s = Recipe.objects.get(id=id)
        can_join=True
        is_customer=False
        u=request.user
        try:
            stu=Review.objects.get(user=u)
            can_join=False
            if stu.recipe==s:
               is_student=True

        except:
            pass
        context={'recipe':s,'can_join':can_join,'is_customer':is_customer}
        return render(request, 'recipedetails.html', context)


from app1.forms import ReviewForm

class AddReview(View):
    def get(self, request,i):
        form = ReviewForm()
        context = {'form': form}
        return render(request, 'addreview.html',context)

    def post(self, request,i):
        form= ReviewForm(request.POST)
        if form.is_valid():
           review= form.save(commit=False)
           recipe = Recipe.objects.get(id=i)
           review.recipe = recipe
           review.user = request.user

           review.save()

           return redirect('app1:recipedetails', id=i)
        return render(request, 'addreview.html', {'form': form})




class DeleteReview(View):
    def get(self, request):
       u=request.user
       s=Review.objects.get(user=u)
       s.delete()
       return redirect('app1:viewrecipe')



class Logout(View):
    def get(self, request):
        logout(request)
        return redirect('app1:login')






