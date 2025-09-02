"""
Shared pytest fixtures for the model testing zoo project.
"""

import tempfile
import shutil
from pathlib import Path
from typing import Generator, Dict, Any
import pytest


@pytest.fixture
def temp_dir() -> Generator[Path, None, None]:
    """Create a temporary directory for test files."""
    temp_path = tempfile.mkdtemp()
    yield Path(temp_path)
    shutil.rmtree(temp_path)


@pytest.fixture
def sample_config() -> Dict[str, Any]:
    """Provide a sample configuration dictionary for testing."""
    return {
        "model_name": "test_model",
        "model_type": "vision_language",
        "max_tokens": 512,
        "temperature": 0.7,
        "batch_size": 4,
        "device": "cpu"
    }


@pytest.fixture
def mock_model_response() -> Dict[str, Any]:
    """Mock model response for testing."""
    return {
        "text": "This is a test response",
        "confidence": 0.95,
        "tokens_used": 10,
        "processing_time": 0.5
    }


@pytest.fixture
def sample_image_path(temp_dir: Path) -> Path:
    """Create a mock image file path for testing."""
    image_path = temp_dir / "test_image.jpg"
    # Create an empty file to simulate an image
    image_path.touch()
    return image_path


@pytest.fixture
def sample_text_data() -> str:
    """Provide sample text data for testing."""
    return "This is a sample text for testing multimodal models."


@pytest.fixture(autouse=True)
def clean_environment(monkeypatch):
    """Clean environment variables for consistent testing."""
    # Remove any environment variables that might affect tests
    env_vars_to_remove = [
        "OPENAI_API_KEY",
        "HUGGINGFACE_TOKEN",
        "CUDA_VISIBLE_DEVICES"
    ]
    for var in env_vars_to_remove:
        monkeypatch.delenv(var, raising=False)


@pytest.fixture
def mock_logger(mocker):
    """Mock logger for testing."""
    return mocker.patch("logging.getLogger")


@pytest.fixture
def mock_requests(mocker):
    """Mock requests library for API testing."""
    return mocker.patch("requests.get")


@pytest.fixture
def capture_stdout(mocker):
    """Capture stdout for testing print statements."""
    return mocker.patch("sys.stdout")