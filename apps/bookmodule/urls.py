from django.urls import path
from . import views

app_name = "books"

urlpatterns = [
    path('', views.index, name="index"),
    path('list_books/', views.list_books, name="list_books"),
    path('<int:bookId>/', views.view_one_book, name="view_one_book"),
    path('aboutus/', views.aboutus, name="aboutus"),
    path('html5/links/', views.html5_links, name="html5_links"),
    path('html5/text/formatting/', views.text_formatting, name="text_formatting"),
    path('html5/listing/', views.html5_listing, name="html5_listing"),
    path('html5/tables/', views.html5_tables, name="html5_tables"),
    path('search/', views.search_books, name='search_books'),
    path('simple/query', views.simple_query, name='simple_query'),
    path('complex/query', views.complex_query, name='complex_query'),
    path('lab8/task1', views.lab8_task1, name='lab8_task1'),
    path('lab8/task2', views.lab8_task2, name='lab8_task2'),
    path('lab8/task3', views.lab8_task3, name='lab8_task3'),
    path('lab8/task4', views.lab8_task4, name='lab8_task4'),
    path('lab8/task5', views.lab8_task5, name='lab8_task5'),
    path('lab8/task7', views.lab8_task7, name='lab8_task7'),
    path('lab9/task1', views.lab9_task1, name='lab9_task1'),
    path('lab9/task2', views.lab9_task2, name='lab9_task2'),
    path('lab9/task3', views.lab9_task3, name='lab9_task3'),
    path('lab9/task4', views.lab9_task4, name='lab9_task4'),
    path('lab9/task5', views.lab9_task5, name='lab9_task5'),
    path('lab9/task6', views.lab9_task6, name='lab9_task6'),

    # Lab 10 - Part 1: CRUD without Django Forms
    path('lab9_part1/listbooks', views.listbooks_part1, name='listbooks_part1'),
    path('lab9_part1/addbook', views.addbook_part1, name='addbook_part1'),
    path('lab9_part1/editbook/<int:id>', views.editbook_part1, name='editbook_part1'),
    path('lab9_part1/deletebook/<int:id>', views.deletebook_part1, name='deletebook_part1'),

    # Lab 10 - Part 2: CRUD using Django Forms
    path('lab9_part2/listbooks', views.listbooks_part2, name='listbooks_part2'),
    path('lab9_part2/addbook', views.addbook_part2, name='addbook_part2'),
    path('lab9_part2/editbook/<int:id>', views.editbook_part2, name='editbook_part2'),
    path('lab9_part2/deletebook/<int:id>', views.deletebook_part2, name='deletebook_part2'),


    # Lab 11 - Task 1
    path('lab11/students/', views.student_list, name='student_list'),
    path('lab11/students/add/', views.student_add, name='student_add'),
    path('lab11/students/edit/<int:id>/', views.student_edit, name='student_edit'),
    path('lab11/students/delete/<int:id>/', views.student_delete, name='student_delete'),

    # Lab 11 - Task 2
    path('lab11/students2/', views.student2_list, name='student2_list'),
    path('lab11/students2/add/', views.student2_add, name='student2_add'),
    path('lab11/students2/edit/<int:id>/', views.student2_edit, name='student2_edit'),
    path('lab11/students2/delete/<int:id>/', views.student2_delete, name='student2_delete'),

    # Lab 11 - Task 3
    path('lab11/courses/', views.course_list, name='course_list'),
    path('lab11/courses/add/', views.course_add, name='course_add'),
]