import unittest
from unittest.mock import patch, MagicMock
from src.github_client import GitHubClient

class TestGitHubClient(unittest.TestCase):

    @patch('src.github_client.requests.get')
    def test_get_repositories_by_topic(self, mock_get):
        # Arrange
        topic = "anl-code-metrics"
        mock_response = MagicMock()
        mock_response.json.return_value = [
            {"name": "repo1", "html_url": "http://github.com/repo1"},
            {"name": "repo2", "html_url": "http://github.com/repo2"}
        ]
        mock_response.status_code = 200
        mock_get.return_value = mock_response

        client = GitHubClient()

        # Act
        repositories = client.get_repositories_by_topic(topic)

        # Assert
        self.assertEqual(len(repositories), 2)
        self.assertEqual(repositories[0]['name'], "repo1")
        self.assertEqual(repositories[1]['name'], "repo2")
        mock_get.assert_called_once_with(f'https://api.github.com/search/repositories?q=topic:{topic}')

    @patch('src.github_client.requests.get')
    def test_get_repositories_by_topic_no_results(self, mock_get):
        # Arrange
        topic = "non-existent-topic"
        mock_response = MagicMock()
        mock_response.json.return_value = {"total_count": 0, "items": []}
        mock_response.status_code = 200
        mock_get.return_value = mock_response

        client = GitHubClient()

        # Act
        repositories = client.get_repositories_by_topic(topic)

        # Assert
        self.assertEqual(repositories, [])
        mock_get.assert_called_once_with(f'https://api.github.com/search/repositories?q=topic:{topic}')

    @patch('src.github_client.requests.get')
    def test_get_repositories_by_topic_api_error(self, mock_get):
        # Arrange
        topic = "anl-code-metrics"
        mock_response = MagicMock()
        mock_response.status_code = 404
        mock_get.return_value = mock_response

        client = GitHubClient()

        # Act
        with self.assertRaises(Exception) as context:
            client.get_repositories_by_topic(topic)

        # Assert
        self.assertTrue('Error fetching repositories' in str(context.exception))
        mock_get.assert_called_once_with(f'https://api.github.com/search/repositories?q=topic:{topic}')

if __name__ == '__main__':
    unittest.main()