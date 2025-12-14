from unittest.mock import patch
import src.cli as cli

@patch("src.cli.requests.post")
def test_cli_add(mock_post):
    mock_post.return_value.json.return_value = {"id": 1, "name": "Milk", "price": 2.99, "stock": 10}
    cli.add.callback("Milk", 2.99, 10)
    mock_post.assert_called()

@patch("src.cli.requests.get")
def test_cli_list(mock_get):
    mock_get.return_value.json.return_value = []
    cli.list.callback()
    mock_get.assert_called()
