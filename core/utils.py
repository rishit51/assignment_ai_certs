from django.shortcuts import get_object_or_404

def get_active_object_or_404(klass, *args, **kwargs):

    kwargs['is_active'] = True
    return get_object_or_404(klass, *args, **kwargs)
