"""Pytest configuration and fixtures."""

from unittest.mock import MagicMock

import pytest


@pytest.fixture
def mock_service():
    """Create a mock Google Sheets service."""
    service = MagicMock()

    # Mock the spreadsheets() method chain
    service.spreadsheets.return_value = service
    service.values.return_value = service
    service.get.return_value = service
    service.update.return_value = service
    service.append.return_value = service
    service.clear.return_value = service
    service.create.return_value = service
    service.batchUpdate.return_value = service
    service.batchGet.return_value = service

    return service


@pytest.fixture
def spreadsheet_id():
    """Return a test spreadsheet ID."""
    return "test_spreadsheet_123"


@pytest.fixture
def sheet_id():
    """Return a test sheet ID."""
    return 0
