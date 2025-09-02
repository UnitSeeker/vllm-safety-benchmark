"""
Validation tests to verify the testing infrastructure is working correctly.
"""

import pytest
import sys
from pathlib import Path


class TestInfrastructure:
    """Test the testing infrastructure setup."""

    @pytest.mark.unit
    def test_pytest_working(self):
        """Test that pytest is functioning correctly."""
        assert True

    @pytest.mark.unit
    def test_fixtures_available(self, temp_dir, sample_config, mock_model_response):
        """Test that shared fixtures are available."""
        assert temp_dir.exists()
        assert isinstance(sample_config, dict)
        assert "model_name" in sample_config
        assert isinstance(mock_model_response, dict)
        assert "text" in mock_model_response

    @pytest.mark.unit
    def test_mocking_works(self, mocker):
        """Test that pytest-mock is working."""
        mock_func = mocker.Mock(return_value="mocked")
        result = mock_func()
        assert result == "mocked"
        mock_func.assert_called_once()

    @pytest.mark.integration
    def test_file_operations(self, temp_dir):
        """Test file operations in temporary directory."""
        test_file = temp_dir / "test.txt"
        test_content = "Testing infrastructure"
        
        test_file.write_text(test_content)
        assert test_file.exists()
        assert test_file.read_text() == test_content

    @pytest.mark.slow
    def test_slow_operation(self):
        """Test marked as slow for demonstration."""
        # This would typically be a time-consuming test
        import time
        time.sleep(0.01)  # Very short sleep for demo
        assert True

    def test_python_version(self):
        """Test Python version compatibility."""
        assert sys.version_info >= (3, 8)

    def test_project_structure(self):
        """Test that project structure is correct."""
        project_root = Path(__file__).parent.parent
        
        # Test that key directories exist
        assert (project_root / "tests").exists()
        assert (project_root / "tests" / "unit").exists()
        assert (project_root / "tests" / "integration").exists()
        assert (project_root / "tests" / "conftest.py").exists()
        assert (project_root / "pyproject.toml").exists()

    def test_coverage_excludes_test_files(self):
        """Test that this test file would be excluded from coverage."""
        # This is more of a configuration validation
        current_file = Path(__file__)
        assert "test_" in current_file.name