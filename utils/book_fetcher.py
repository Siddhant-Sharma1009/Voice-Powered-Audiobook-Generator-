import requests


def search_book(title):
    url = f"https://gutendex.com/books?search={title}"

    try:
        response = requests.get(url, timeout=15)
        response.raise_for_status()

        data = response.json()

        if data["results"]:
            return data["results"][0]

    except Exception as e:
        print("Search Error:", e)

    return None


def get_book_text(book):

    formats = book.get("formats", {})

    text_url = (
        formats.get("text/plain; charset=utf-8")
        or formats.get("text/plain")
    )

    if not text_url:
        return None

    try:
        response = requests.get(
            text_url,
            timeout=30
        )

        response.raise_for_status()

        return response.text

    except Exception as e:
        print("Download Error:", e)

    return None