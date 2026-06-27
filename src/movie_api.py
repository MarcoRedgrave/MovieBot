import requests


def get_movieinfo(movie_id):
    url = f'https://moviesapi.ir/api/v1/movies/{movie_id}'
    response = requests.get(url)
    if response.status_code != 200:
        return 'ERROR'
    else:
        response = response.json()
        title = response['title']
        year = response['year']
        country = response['country']
        imdb_rate = response['imdb_rating']
        return title,year,country, imdb_rate


def get_movieinfo_byName(movie_name):
    url = "https://moviesapi.ir/api/v1/movies"

    response = requests.get(url,params={"q": movie_name})
    if response.status_code != 200:
        return "ERROR"
    else:
        response = response.json()
        response = response['data'][0]
        title = response['title']
        year = response['year']
        country = response['country']
        imdb_rate = response['imdb_rating']
        return title,year,country, imdb_rate

def get_top_movies():
    url = "https://moviesapi.ir/api/v1/movies"
    response = requests.get(url)
    if response.status_code != 200:
        return "ERROR"
    movies = response.json()["data"][:10]
    return movies