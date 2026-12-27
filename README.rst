==============
City Locations
==============

City Locations is a Django app that can be installed in an existing Django project.

Documentation: https://toddpy-django-cityloc-pkg.readthedocs.io/en/latest/

Installation
------------

1. Add "citylocations" to INSTALLED_APPS in settings.py::

       INSTALLED_APPS = [
           # Keep your existing apps.
           'citylocations',
       ]

2. If the project does not already route to citylocations, include its URLconf in urls.py::

       from django.urls import include, path

       urlpatterns += [
           path('', include('citylocations.urls')),
       ]

3. Start the development server and visit http://127.0.0.1:8000/
