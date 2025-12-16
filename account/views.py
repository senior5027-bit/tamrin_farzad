from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required

from .forms import FarzadRegisterForm
from .models import Profile


@login_required
def profile_view(request):
    profile = get_object_or_404(Profile, user=request.user)
    return render(request, 'profile.html', {'profile': profile})


def register(request):
    if request.method == 'POST':
        form = FarzadRegisterForm(request.POST)
        if form.is_valid():
            user = form.save()   # ✅ ساخت کاربر

            # ✅ ساخت پروفایل برای کاربر جدید
            Profile.objects.create(
                user=user,
                first_name=user.username,
                last_name='',
                bio=''
            )

            login(request, user)
            return redirect('account:profile')
    else:
        form = FarzadRegisterForm()

    return render(request, 'register.html', {'form': form})
