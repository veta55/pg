from sixth import download_url_and_get_all_hrefs
from unittest.mock import patch


@patch("sixth.requests.get")
def test_download_url_and_get_all_hrefs(mock_get):
    data = '<html><body><a id="1" href="https://www.jcu.cz">odkaz</a><div><a href="http://ef.jcu.cz/kontakty">kontakty</a></div></body></html>'
response
    response.ok
    response.content = data
    
    request = MagicMock(return_value=)

    mock_get.return_value.status_code = 200
    mock_get.return_value.text = data

    href = download_url_and_get_all_hrefs("xxx")

    assert href == [
        "https://www.jcu.cz",
        "http://ef.jcu.cz/kontakty",
    ]
    mock_get.assert_called_once_with("xxx")