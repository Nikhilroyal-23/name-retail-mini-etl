"""
Tests for the ETL module.
"""
import pytest
from src.etl import extract_transform_load


@pytest.fixture
def cleaned_data():
    """Fixture to get cleaned data."""
    return extract_transform_load()


def test_revenue_column_exists_and_non_negative(cleaned_data):
    """Test that revenue column exists and all values are non-negative."""
    assert 'revenue' in cleaned_data.columns
    assert (cleaned_data['revenue'] >= 0).all()


def test_missing_quantity_filled_with_one(cleaned_data):
    """Test that missing quantities are filled with 1."""
    # Check no NaN values in quantity after transform
    assert cleaned_data['quantity'].isna().sum() == 0
    # Check that quantity is integer type
    assert cleaned_data['quantity'].dtype == int
    # Check that at least one quantity is 1 (from filling)
    assert (cleaned_data['quantity'] == 1).sum() > 0
