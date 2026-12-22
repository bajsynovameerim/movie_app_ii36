from rest_framework import routers
from django.urls import path, include
from .views import  (UserProfileListAPIView,UserProfileDetailAPIView,CategoryListAPIView,CategoryDetailAPIView,CountryListAPIView,CountryDetailAPIView,GenreListAPIView,
                     GenreDetailAPIView,DirectorListAPIView,DirectorDetailAPIView,ActorListAPIView,ActorDetailAPIView,RegisterView,LoginView,LogoutView,
                     MovieListAPIView,MovieDetailAPIView,FavoriteViewSet,FavoriteMovieViewSet,HistoryAPIView,ReviewCreateAPIView)

router = routers.DefaultRouter()

router.register(r'favorite',FavoriteViewSet)
router.register(r'favorite-movie',FavoriteMovieViewSet)


urlpatterns =[
    path('register/', RegisterView.as_view(), name='user_register'),
    path('login/', LoginView.as_view(), name='user_login'),
    path('logout/', LogoutView.as_view(), name='user_logout'),
    path('', include(router.urls)),
    path('category/', CategoryListAPIView.as_view(),name='category-list'),
    path('category/<int:pk>/', CategoryDetailAPIView.as_view(), name='category-detail'),
    path('genre/',GenreListAPIView.as_view(),name='genre-list'),
    path('genre/<int:pk>/', GenreDetailAPIView.as_view(), name='genre-detail'),
    path('movies/', MovieListAPIView.as_view(), name='movie-list'),
    path('movies/<int:pk>/', MovieDetailAPIView.as_view(), name='movie-detail'),
    path('country/',CountryListAPIView.as_view(), name='country-list'),
    path('country/<int:pk>/',CountryDetailAPIView.as_view(), name='country-detail'),
    path('director/', DirectorListAPIView.as_view(), name='director-list'),
    path('director/<int:pk>/', DirectorDetailAPIView.as_view(), name='director-detail'),
    path('actor/', ActorListAPIView.as_view(), name='actor-list'),
    path('actor/<int:pk>/', ActorDetailAPIView.as_view(), name='actor-detail'),
    path('user/', UserProfileListAPIView.as_view(), name='user-list'),
    path('user/<int:pk>/', UserProfileDetailAPIView.as_view(), name='user-detail'),
    path('history/', HistoryAPIView.as_view(), name='history-list'),
    path('comment/create', ReviewCreateAPIView.as_view(), name='comment-create'),

]