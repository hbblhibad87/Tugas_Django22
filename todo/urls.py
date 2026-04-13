from django.urls import path

# import View dari todo Application
from .views import index_view, detail_view, create_view, update_view, delete_view

app_name = 'todo'
urlpatterns = [
    # route untuk halaman daftar task
    path('', index_view, name='index'),
    # route untuk halaman detail task
    path('<int:task_id>', detail_view, name='detail'),
    # route untuk halaman tambah task
    path('create/', create_view, name='create'),
    # route untuk halaman ubah task
    path('<int:task_id>/update/', update_view, name='update'),
    # route untuk halaman hapus task
    path('<int:task_id>/delete/', delete_view, name='delete'),
]
