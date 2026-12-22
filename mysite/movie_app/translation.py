from .models import Category, Country,Genre,Movie,MovieLanguage,Director,Actor
from modeltranslation.translator import TranslationOptions,register

@register(Category)
class CategoryTranslationOptions(TranslationOptions):
    fields = ('category_name',)

@register(Country)
class CountryTranslationOptions(TranslationOptions):
    fields = ('country_name',)

@register(Genre)
class GenreTranslationOptions(TranslationOptions):
    fields = ('genre_name',)

@register(Movie)
class MovieTranslationOptions(TranslationOptions):
    fields = ('movie_name','slogan','description')

@register(MovieLanguage)
class MovieLanguageTranslationOptions(TranslationOptions):
    fields = ('language',)

@register(Director)
class DirectorTranslationOptions(TranslationOptions):
    fields = ('director_name','bio',)

@register(Actor)
class ActorTranslationOptions(TranslationOptions):
    fields = ('actor_name','bio')