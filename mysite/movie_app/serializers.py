from rest_framework import serializers
from .models import (UserProfile, Category, Country,Genre,
                     Movie,MovieLanguage,Director,Actor,Rating,
                     Review,ReviewLike,Favorite,FavoriteMovie,History)
from rest_framework_simplejwt.tokens import RefreshToken
from django.contrib.auth import authenticate


class UserRegisterSerializer(serializers.ModelSerializer):
    class Meta:
        model = UserProfile
        fields = ('username', 'email', 'password', 'first_name', 'last_name',
                  'age', 'phone_number')
        extra_kwargs = {'password': {'write_only': True}}

    def create(self, validated_data):
        user = UserProfile.objects.create_user(**validated_data)
        return user

    def to_representation(self, instance):
        refresh = RefreshToken.for_user(instance)
        return {
            'user': {
                'username': instance.username,
                'email': instance.email,
            },
            'access': str(refresh.access_token),
            'refresh': str(refresh),
        }


class LoginSerializer(serializers.Serializer):
    username = serializers.CharField()
    password = serializers.CharField(write_only=True)

    def validate(self, data):
        user = authenticate(**data)
        if user and user.is_active:
            return user
        raise serializers.ValidationError("Неверные учетные данные")

    def to_representation(self, instance):
        refresh = RefreshToken.for_user(instance)
        return {
            'user': {
                'username': instance.username,
                'email': instance.email,
            },
            'access': str(refresh.access_token),
            'refresh': str(refresh),
        }


class UserProfileListSerializers(serializers.ModelSerializer):
    class Meta:
        model = UserProfile
        fields = [ 'id','first_name','last_name','avatar']

class UserProfileDetailSerializers(serializers.ModelSerializer):
    class Meta:
        model = UserProfile
        fields = '__all__'

class UserProfileNameReviewSerializers(serializers.ModelSerializer):
    class Meta:
        model = UserProfile
        fields = ['first_name','last_name','avatar']

class CategoryListSerializers(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields =['id','category_name']

class GenreNameSerializers(serializers.ModelSerializer):
    class Meta:
        model = Genre
        fields =['genre_name']


class GenreListSerializers(serializers.ModelSerializer):
    class Meta:
        model = Genre
        fields =['id','genre_name']


class CategoryDetailSerializers(serializers.ModelSerializer):
    genre_category = GenreListSerializers(many=True, read_only=True)
    class Meta:
        model = Category
        fields =['category_name','genre_category']


class CountryListSerializers(serializers.ModelSerializer):
    class Meta:
        model = Country
        fields = ['id','country_name']


class CountryNameSerializers(serializers.ModelSerializer):
    class Meta:
        model = Country
        fields = ['country_name']


class MovieListSerializers(serializers.ModelSerializer):
    country = CountryNameSerializers(many=True)
    genre = GenreNameSerializers(many=True)
    year = serializers.DateField(format='%d-%m-%Y')
    class Meta:
        model = Movie
        fields = ['id','movie_name','movie_image','year','country','genre']


class MovieNameSerializers(serializers.ModelSerializer):
    class Meta:
        model = Movie
        fields = ['id','movie_name']


class CountryDetailSerializers(serializers.ModelSerializer):
    country_movie = MovieListSerializers(many=True,read_only=True)
    class Meta:
        model = Country
        fields = ['country_name','country_movie']

class GenreDetailSerializers(serializers.ModelSerializer):
    genre_movie = MovieListSerializers(many=True,read_only=True)
    class Meta:
        model = Genre
        fields =['genre_name','genre_movie']



class MovieLanguageSerializers(serializers.ModelSerializer):
    class Meta:
        model = MovieLanguage
        fields = ['id','language','video']

class DirectorListSerializers(serializers.ModelSerializer):
    class Meta:
        model = Director
        fields = ['director_name']

class DirectorDetailSerializers(serializers.ModelSerializer):
    director_movie = MovieListSerializers(many=True,read_only=True)
    class Meta:
        model = Director
        fields = ['director_name','director_image','bio','age','birthday','director_movie']

class ActorListSerializers(serializers.ModelSerializer):
    class Meta:
        model = Actor
        fields = ['actor_name']

class ActorDetailSerializers(serializers.ModelSerializer):
    actor_movie = MovieListSerializers(many=True,read_only=True)
    class Meta:
        model = Actor
        fields = ['actor_name','actor_image','bio','age','birthday','actor_movie']

class RatingSerializers(serializers.ModelSerializer):
    class Meta:
        model = Rating
        fields = '__all__'

class ReviewSerializers(serializers.ModelSerializer):
    user = UserProfileNameReviewSerializers()
    created_date = serializers.DateTimeField(format='%d-%m-%Y %H:%M')
    count_like = serializers.SerializerMethodField()
    class Meta:
        model = Review
        fields = ['user','created_date','comment','parent','count_like']

    def get_count_like(self, obj):
        return obj.get_count_like()

class ReviewLikeSerializers(serializers.ModelSerializer):
    class Meta:
        model = ReviewLike
        fields = '__all__'

class MovieDetailSerializers(serializers.ModelSerializer):
    country = CountryNameSerializers(many=True)
    genre = GenreNameSerializers(many=True)
    director = DirectorListSerializers(many=True)
    actor = ActorListSerializers(many=True)
    year = serializers.DateField(format='%d-%m-%Y')
    movie_language = MovieLanguageSerializers(many=True,read_only=True)
    movie_review = ReviewSerializers(many=True,read_only=True)
    average_rating = serializers.SerializerMethodField()
    count_people = serializers.SerializerMethodField()

    class Meta:
        model = Movie
        fields = ['movie_name','movie_image','movie_trailer','status_movie','slogan','year','country',
                  'director','genre','types','movie_time','actor','description',
                  'movie_language','average_rating','count_people','movie_review']

        def get_average_rating(self,obj):
            return obj.get_average_rating()

        def get_count_people(self, obj):
            return obj.get_count_people()

class FavoriteSerializers(serializers.ModelSerializer):
    class Meta:
        model = Favorite
        fields = '__all__'


class ReviewCreateSerializers(serializers.ModelSerializer):
    class Meta:
        model = Review
        fields = '__all__'

class FavoriteMovieSerializers(serializers.ModelSerializer):
    class Meta:
        model = FavoriteMovie
        fields = '__all__'

class HistorySerializers(serializers.ModelSerializer):
    movie = MovieNameSerializers()
    viewed = serializers.DateTimeField(format('%d-%m-%Y %H:%M'))
    class Meta:
        model = History
        fields = ['id','movie','viewed']