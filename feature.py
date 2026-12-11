def extract_feature(url):
    url=url.lower()
    features=[
        len(url),
        url.count('.'),
        url.count('_'),
        url.count('@'),
        url.count('/'),
        url.count('https'),
        url.count('login'),
        url.count('verify')
    ]

    return features