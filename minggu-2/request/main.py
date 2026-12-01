from concurrent.futures import ThreadPoolExecutor
from requests.adapters import HTTPAdapter
from urllib3 import Retry

import requests


def main():
    params = {'q': 'rust', 'page': 1, 'per_page':10}
    r = requests.get('https://api.github.com/users/arufadesuwa', params=params) # GET pakai params
    print(r.url)
    print(r.status_code)
    data = r.json()
    print(data['login'])

    data = {'title': 'ini judul', 'body': 'ini content'}

    response = requests.post('https://jsonplaceholder.typicode.com/posts', json=data) # ini POST
    print(response.json()['id'])

    headers = {
        "Authorization": "Bearer ghp_xxxxxxxxxxxx",
        "Accept": "application/json",
        "User-Agent": "MyApp/1.0"
    }

    response = requests.get("https://api.github.com/user", headers=headers) # ini pakai headers

    try:
        response = requests.get('https://api.example.com/data', timeout=5)
        response.raise_for_status()
        data = response.json()
    except requests.exceptions.Timeout:
        print('request timeout')
    except requests.exceptions.HTTPError as e:
        print(f'HTTP Error: {e} - status: {e.response.status_code}')
    except requests.exceptions.ConnectionError:
        print('gagal konek, cek internet')
    except requests.exceptions.JSONDecodeError:
        print('response bukan json valid')
    except requests.exceptions.RequestException as e:
        print(f'error lain: {e}')

    # Nimpa data
    requests.put("https://api.example.com/posts/1", json={"title": "Baru"})

    # Ngubah sebagian
    requests.patch("https://api.example.com/posts/1", json={"title": "Patch"})

    # Delete
    requests.delete("https://api.example.com/posts/1")

    session = requests.Session()
    session.headers.update({"Authorization": "Bearer token"})

    # request banyak
    r1 = session.get("https://api.example.com/users/1")
    r2 = session.get("https://api.example.com/users/2")
    r3 = session.get("https://api.example.com/users/3")

    # Tutup session
    session.close()

    retry_strategion = Retry(
        total=3, # ngulang 3 kali kalo gagal
        status_forcelist=[429, 500, 502, 503, 504], # ngulangnya cuma buat status code ini
        backoff_factor=1, # jeda antar retry
        allowed_methods=['GET']
    )

    adapter = HTTPAdapter(max_retries=retry_strategion)
    session = requests.Session()
    session.mount('https://', adapter)
    session.mount('http://', adapter)

    response = session.get("https://api.example.com/data")

    with open('nama_file.pdf', 'rb') as f: # upload file
        files = {'files': f}
        response = requests.post('https://api.example.com/upload', files=files)

    response = requests.get("https://example.com/large-file.zip")
    with open("file.zip", "wb") as f:
        f.write(response.content)  # boros memory

    # stream
    response = requests.get("https://example.com/large-file.zip", stream=True)
    with open("file.zip", "wb") as f:
        for chunk in response.iter_content(chunk_size=8192):#8kb perchunk  # noqa: FURB122
            f.write(chunk)

    urls = [
        "https://api.example.com/users/1",
        "https://api.example.com/users/2",
        "https://api.example.com/users/3",
        "https://api.example.com/users/4",
    ]

    def fetch(url):
        return requests.get(url)

    with ThreadPoolExecutor(max_workers=4) as eksekutor_handal:
        res = list(eksekutor_handal.map(fetch, urls))

    print(res)

def get_github_user(username, token=None):
    session = requests.session()
    retry = Retry(total=3, backoff_factor=1)
    session.mount('https://', HTTPAdapter(max_retries=retry))
    headers = {"Accept": "application/vnd.github.v3+json"}
    if token:
        headers["Authorization"] = f"token {token}"
    try:
        response = session.get(f'https://api.github.com/users/{username}', headers=headers, timeout=10)
        response.raise_for_status()
        user = response.json()
        remaining = response.headers.get("X-RateLimit-Remaining")
        if remaining and int(remaining) < 10:
            print(f'rate limit: {remaining}')
        return {
            'username': user['login'],
            'name': user.get('name'),
            'bio': user.get('bio'),
            "public_repos": user["public_repos"],
            "followers": user["followers"],
            "url": user["html_url"],
        }
    except requests.exceptions.RequestException as e:
        print(f'error: {e}')
        return None



if __name__ == "__main__":
    main()
    user = get_github_user('arufadesuwa')
    print(user)
