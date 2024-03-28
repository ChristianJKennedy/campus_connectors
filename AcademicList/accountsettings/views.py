from django.contrib.auth import update_session_auth_hash
from django.shortcuts import render, redirect
from .forms import CustomPasswordChangeForm, AccountDeletionForm
from django.contrib.auth.models import User
from django.contrib import messages
from django.contrib.auth.decorators import login_required

# Create your views here.
def settings_view(request):
    # Placeholder for your settings page
    return render(request, 'accountsettings/settings.html')

@login_required
def change_password(request):
    if request.method == 'POST':
        form = CustomPasswordChangeForm(user=request.user, data=request.POST)
        if form.is_valid():
            form.save()
            update_session_auth_hash(request, form.user)  # Important to keep the user logged in
            messages.success(request, 'Your password was successfully updated!')
            return redirect('change_password_done')
    else:
        form = CustomPasswordChangeForm(user=request.user)
    return render(request, 'accountsettings/change_password.html', {'form': form})

@login_required
def delete_account(request):
    user = request.user
    try:
        userprofile = user.userprofile
    except User.userprofile.RelatedObjectDoesNotExist:
        userprofile = None

    if request.method == 'POST':
        form = AccountDeletionForm(request.POST)
        if form.is_valid() and form.cleaned_data.get('confirm'):
            # Delete UserProfile if it exists
            if userprofile:
                userprofile.delete()
            user.delete()
            messages.success(request, 'Your account has been deleted.')
            return redirect('login')  # Or wherever you want to redirect to after deletion
    else:
        form = AccountDeletionForm()

    return render(request, 'accountsettings/delete_account.html', {'form': form})


def change_password_done(request):
    # Your logic here, e.g., render a simple template that says 'Password change successful.'
    return render(request, 'accountsettings/change_password_done.html')
