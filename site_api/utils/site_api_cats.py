import requests

def _make_response(method, url, params=None, timeout = 10, success = 200):
    response = requests.request(
        method=method,
        url=url,
        params=params,
        timeout = timeout,
    )

    status_code = response.status_code
    if status_code == success:
        return response
    return status_code


def _get_cat_fact(url, func=_make_response):
    response = func(
        method="GET",
        url=url,
    )

    if response:
        return response.json()
    return None

class SiteApiInterface():
    @staticmethod
    def get_date_fact(url):
        return _get_cat_fact(url)

if __name__ == '__main__':
    fact = SiteApiInterface.get_date_fact()  # через метод класса
    print(fact['data'])