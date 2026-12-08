import sys
import unittest
from pathlib import Path
from unittest.mock import patch, Mock
import subprocess


# Ajouter le dossier src au chemin d'importation
PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_ROOT / "src"))

from ping import ping_host


class TestPing(unittest.TestCase):

    @patch("ping.subprocess.run")
    @patch("ping.platform.system", return_value="Windows")
    def test_ping_success(self, mock_system, mock_run):
        """Vérifie le comportement lorsque la machine répond."""

        mock_run.return_value = Mock(
            returncode=0,
            stdout="Réponse de 8.8.8.8 : octets=32 temps=20 ms"
        )

        result = ping_host("8.8.8.8")

        self.assertTrue(result)
        mock_run.assert_called_once_with(
            ["ping", "-n", "4", "8.8.8.8"],
            capture_output=True,
            text=True,
            encoding="cp850",
            timeout=10
        )

    @patch("ping.subprocess.run")
    @patch("ping.platform.system", return_value="Windows")
    def test_ping_failure(self, mock_system, mock_run):
        """Vérifie le comportement lorsque la machine ne répond pas."""

        mock_run.return_value = Mock(
            returncode=1,
            stdout="Délai d'attente de la demande dépassé."
        )

        result = ping_host("192.0.2.1")

        self.assertFalse(result)

    @patch("ping.subprocess.run")
    @patch("ping.platform.system", return_value="Windows")
    def test_ping_timeout(self, mock_system, mock_run):
        """Vérifie le comportement lorsque le délai est dépassé."""

        mock_run.side_effect = subprocess.TimeoutExpired(
            cmd=["ping", "-n", "4", "8.8.8.8"],
            timeout=10
        )

        result = ping_host("8.8.8.8")

        self.assertFalse(result)


if __name__ == "__main__":
    unittest.main()
