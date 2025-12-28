"""Tests for TOON formatters for new tools."""

from src.google_sheets_mcp.formatter import OutputFormat, TOONFormatter


class TestFormulaFormatters:
    """Tests for formula tool formatters."""

    def test_read_formulas_minimal(self):
        """Test read_formulas formatter in minimal mode."""
        formatter = TOONFormatter(OutputFormat.MINIMAL)
        result = {"range": "Sheet1!A1:B2", "formulas": [["=SUM(A1:A5)", "=AVERAGE(B1:B5)"]]}
        formatted = formatter.format_response("read_formulas", result)
        assert "f" in formatted
        assert formatted["f"] == result["formulas"]
        assert "range" not in formatted

    def test_read_formulas_compact(self):
        """Test read_formulas formatter in compact mode."""
        formatter = TOONFormatter(OutputFormat.COMPACT)
        result = {"range": "Sheet1!A1:B2", "formulas": [["=SUM(A1:A5)"]]}
        formatted = formatter.format_response("read_formulas", result)
        assert "formulas" in formatted
        assert "range" not in formatted

    def test_write_formulas_minimal(self):
        """Test write_formulas formatter in minimal mode."""
        formatter = TOONFormatter(OutputFormat.MINIMAL)
        result = {"updated_range": "Sheet1!C1:C3", "updated_rows": 3, "updated_cells": 3}
        formatted = formatter.format_response("write_formulas", result)
        assert formatted == {"cells": 3}


class TestNamedRangeFormatters:
    """Tests for named range formatters."""

    def test_create_named_range_minimal(self):
        """Test create_named_range formatter in minimal mode."""
        formatter = TOONFormatter(OutputFormat.MINIMAL)
        result = {"named_range_id": "range_123", "name": "SalesData"}
        formatted = formatter.format_response("create_named_range", result)
        assert formatted == {"id": "range_123"}

    def test_create_named_range_compact(self):
        """Test create_named_range formatter in compact mode."""
        formatter = TOONFormatter(OutputFormat.COMPACT)
        result = {"named_range_id": "range_123", "name": "SalesData"}
        formatted = formatter.format_response("create_named_range", result)
        assert formatted == {"id": "range_123", "name": "SalesData"}

    def test_list_named_ranges_minimal(self):
        """Test list_named_ranges formatter in minimal mode."""
        formatter = TOONFormatter(OutputFormat.MINIMAL)
        result = {
            "named_ranges": [
                {"id": "r1", "name": "Sales", "range": {}},
                {"id": "r2", "name": "Expenses", "range": {}},
            ]
        }
        formatted = formatter.format_response("list_named_ranges", result)
        assert "ranges" in formatted
        assert formatted["ranges"] == ["Sales", "Expenses"]

    def test_list_named_ranges_compact(self):
        """Test list_named_ranges formatter in compact mode."""
        formatter = TOONFormatter(OutputFormat.COMPACT)
        result = {
            "named_ranges": [
                {"id": "r1", "name": "Sales", "range": {}},
                {"id": "r2", "name": "Expenses", "range": {}},
            ]
        }
        formatted = formatter.format_response("list_named_ranges", result)
        assert "ranges" in formatted
        assert len(formatted["ranges"]) == 2
        assert formatted["ranges"][0] == {"id": "r1", "name": "Sales"}


class TestAdvancedFormattingFormatters:
    """Tests for advanced formatting formatters."""

    def test_format_cells_advanced_minimal(self):
        """Test format_cells_advanced formatter in minimal mode."""
        formatter = TOONFormatter(OutputFormat.MINIMAL)
        result = {"formatted": True}
        formatted = formatter.format_response("format_cells_advanced", result)
        assert formatted == {"ok": True}

    def test_format_cells_advanced_compact(self):
        """Test format_cells_advanced formatter in compact mode."""
        formatter = TOONFormatter(OutputFormat.COMPACT)
        result = {"formatted": True}
        formatted = formatter.format_response("format_cells_advanced", result)
        assert formatted == {"ok": True}


class TestDataValidationFormatters:
    """Tests for data validation formatters."""

    def test_set_data_validation_minimal(self):
        """Test set_data_validation formatter in minimal mode."""
        formatter = TOONFormatter(OutputFormat.MINIMAL)
        result = {"validation_set": True}
        formatted = formatter.format_response("set_data_validation", result)
        assert formatted == {"ok": True}

    def test_set_data_validation_compact(self):
        """Test set_data_validation formatter in compact mode."""
        formatter = TOONFormatter(OutputFormat.COMPACT)
        result = {"validation_set": True}
        formatted = formatter.format_response("set_data_validation", result)
        assert formatted == {"ok": True}


class TestDimensionOperationFormatters:
    """Tests for dimension operation formatters."""

    def test_insert_dimension_minimal(self):
        """Test insert_dimension formatter in minimal mode."""
        formatter = TOONFormatter(OutputFormat.MINIMAL)
        result = {"inserted": True, "dimension": "ROWS", "count": 5}
        formatted = formatter.format_response("insert_dimension", result)
        assert formatted == {"ok": True}

    def test_insert_dimension_compact(self):
        """Test insert_dimension formatter in compact mode."""
        formatter = TOONFormatter(OutputFormat.COMPACT)
        result = {"inserted": True, "dimension": "ROWS", "count": 5}
        formatted = formatter.format_response("insert_dimension", result)
        assert formatted == {"count": 5}

    def test_delete_dimension_minimal(self):
        """Test delete_dimension formatter in minimal mode."""
        formatter = TOONFormatter(OutputFormat.MINIMAL)
        result = {"deleted": True, "dimension": "COLUMNS", "count": 3}
        formatted = formatter.format_response("delete_dimension", result)
        assert formatted == {"ok": True}

    def test_delete_dimension_compact(self):
        """Test delete_dimension formatter in compact mode."""
        formatter = TOONFormatter(OutputFormat.COMPACT)
        result = {"deleted": True, "dimension": "COLUMNS", "count": 3}
        formatted = formatter.format_response("delete_dimension", result)
        assert formatted == {"count": 3}

    def test_auto_resize_dimensions_minimal(self):
        """Test auto_resize_dimensions formatter in minimal mode."""
        formatter = TOONFormatter(OutputFormat.MINIMAL)
        result = {"resized": True}
        formatted = formatter.format_response("auto_resize_dimensions", result)
        assert formatted == {"ok": True}


class TestAdvancedOperationFormatters:
    """Tests for advanced operation formatters."""

    def test_find_replace_minimal(self):
        """Test find_replace formatter in minimal mode."""
        formatter = TOONFormatter(OutputFormat.MINIMAL)
        result = {"occurrences_changed": 5, "find": "old", "replace": "new"}
        formatted = formatter.format_response("find_replace", result)
        assert formatted == {"count": 5}

    def test_find_replace_compact(self):
        """Test find_replace formatter in compact mode."""
        formatter = TOONFormatter(OutputFormat.COMPACT)
        result = {"occurrences_changed": 5, "find": "old", "replace": "new"}
        formatted = formatter.format_response("find_replace", result)
        assert formatted == {"changed": 5}

    def test_duplicate_sheet_minimal(self):
        """Test duplicate_sheet formatter in minimal mode."""
        formatter = TOONFormatter(OutputFormat.MINIMAL)
        result = {"sheet_id": 123, "title": "Copy of Sheet1"}
        formatted = formatter.format_response("duplicate_sheet", result)
        assert formatted == {"id": 123}

    def test_duplicate_sheet_compact(self):
        """Test duplicate_sheet formatter in compact mode."""
        formatter = TOONFormatter(OutputFormat.COMPACT)
        result = {"sheet_id": 123, "title": "Copy of Sheet1"}
        formatted = formatter.format_response("duplicate_sheet", result)
        assert formatted == {"id": 123, "name": "Copy of Sheet1"}

    def test_sort_range_minimal(self):
        """Test sort_range formatter in minimal mode."""
        formatter = TOONFormatter(OutputFormat.MINIMAL)
        result = {"sorted": True}
        formatted = formatter.format_response("sort_range", result)
        assert formatted == {"ok": True}

    def test_sort_range_compact(self):
        """Test sort_range formatter in compact mode."""
        formatter = TOONFormatter(OutputFormat.COMPACT)
        result = {"sorted": True}
        formatted = formatter.format_response("sort_range", result)
        assert formatted == {"ok": True}

    def test_merge_cells_minimal(self):
        """Test merge_cells formatter in minimal mode."""
        formatter = TOONFormatter(OutputFormat.MINIMAL)
        result = {"merged": True}
        formatted = formatter.format_response("merge_cells", result)
        assert formatted == {"ok": True}

    def test_merge_cells_compact(self):
        """Test merge_cells formatter in compact mode."""
        formatter = TOONFormatter(OutputFormat.COMPACT)
        result = {"merged": True}
        formatted = formatter.format_response("merge_cells", result)
        assert formatted == {"ok": True}

    def test_unmerge_cells_minimal(self):
        """Test unmerge_cells formatter in minimal mode."""
        formatter = TOONFormatter(OutputFormat.MINIMAL)
        result = {"unmerged": True}
        formatted = formatter.format_response("unmerge_cells", result)
        assert formatted == {"ok": True}

    def test_unmerge_cells_compact(self):
        """Test unmerge_cells formatter in compact mode."""
        formatter = TOONFormatter(OutputFormat.COMPACT)
        result = {"unmerged": True}
        formatted = formatter.format_response("unmerge_cells", result)
        assert formatted == {"ok": True}
