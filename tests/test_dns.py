import sys
import unittest
from pathlib import Path
from unittest.mock import patch
import socket


# Ajouter le dossier src au chemin d'importation
PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_ROOT / "src"))

from dns import resolve_dns


class TestDNS(unittest.TestCase):

    @patch("dns.socket.gethostbyname")
    def test_resolve_dns_success(self, mock_dns):
        """Vérifie qu'un domaine est correctement résolu."""

        mock_dns.return_value = "142.251.142.14"

        result = resolve_dns("google.com")

        self.assertEqual(result, "142.251.142.14")
        mock_dns.assert_called_once_with("google.com")

    @patch("dns.socket.gethostbyname")
    def test_resolve_dns_failure(self, mock_dns):
        """Vérifie le comportement en cas d'échec DNS."""

        mock_dns.side_effect = socket.gaierror

        result = resolve_dns("domaine-inexistant.test")

        self.assertIsNone(result)


if __name__ == "__main__":
    unittest.main()
