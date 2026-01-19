import unittest
from unittest.mock import patch, MagicMock
from src.repository_service import RepositoryService

class TestRepositoryService(unittest.TestCase):

    @patch('src.github_client.GitHubClient')
    def test_fetch_repositories(self, MockGitHubClient):
        # Arrange
        topic = "anl-code-metrics"
        mock_client = MockGitHubClient.return_value
        mock_client.get_repositories_by_topic.return_value = [
            {"name": "repo1", "topics": ["anl-code-metrics"]},
            {"name": "repo2", "topics": ["anl-code-metrics"]},
            {"name": "repo3", "topics": ["other-topic"]}
        ]
        
        service = RepositoryService(mock_client)

        # Act
        repositories = service.fetch_repositories(topic)

        # Assert
        self.assertEqual(len(repositories), 2)
        self.assertEqual(repositories[0]['name'], "repo1")
        self.assertEqual(repositories[1]['name'], "repo2")

    @patch('src.github_client.GitHubClient')
    def test_fetch_repositories_no_matching_topic(self, MockGitHubClient):
        # Arrange
        topic = "non-existent-topic"
        mock_client = MockGitHubClient.return_value
        mock_client.get_repositories_by_topic.return_value = [
            {"name": "repo1", "topics": ["another-topic"]},
            {"name": "repo2", "topics": ["different-topic"]}
        ]
        
        service = RepositoryService(mock_client)

        # Act
        repositories = service.fetch_repositories(topic)

        # Assert
        self.assertEqual(len(repositories), 0)

if __name__ == '__main__':
    unittest.main()