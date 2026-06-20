from django.urls import path
from .views import ( 
    RecipeListView,
    RecipeDetailView,
    RecipeCreateView,
    RecipeUpdateView,
    RecipeDeleteView
)

urlpatterns = [

    path('', RecipeListView.as_view(), name='recipe_list'),
    path('create/', RecipeCreateView.as_view(), name='recipe_create'),
    path('<slug:slug>/', RecipeDetailView.as_view(), name='recipe_detail'),
    path('<slug:slug>/update/', RecipeUpdateView.as_view(), name='recipe_update'),
    path('<slug:slug>/delete/', RecipeDeleteView.as_view(), name='recipe_delete'),
]