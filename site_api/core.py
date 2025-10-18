from settings import Settings
from site_api.utils.site_api_cats import SiteApiInterface

settings = Settings()
def aaa():
    url = settings.HOST_API_KEY
    fact = SiteApiInterface.get_date_fact(url)
    return fact['data']

if __name__ == '__main__':
    print(fact['data'])
