"""Tests for newly added Google Sheets tools."""

import pytest

from src.google_sheets_mcp.tools import execute_tool


class TestFormulaTools:
    """Tests for formula reading and writing tools."""

    @pytest.mark.asyncio
    async def test_read_formulas(self, mock_service, spreadsheet_id):
        """Test reading formulas from cells."""
        # Setup mock response
        mock_service.execute.return_value = {
            "sheets": [
                {
                    "data": [
                        {
                            "rowData": [
                                {
                                    "values": [
                                        {
                                            "userEnteredValue": {"formulaValue": "=SUM(A1:A5)"},
                                            "formattedValue": "150",
                                        },
                                        {
                                            "userEnteredValue": {"numberValue": 10},
                                            "formattedValue": "10",
                                        },
                                    ]
                                },
                                {
                                    "values": [
                                        {
                                            "userEnteredValue": {"formulaValue": "=AVERAGE(B1:B5)"},
                                            "formattedValue": "25.5",
                                        }
                                    ]
                                },
                            ]
                        }
                    ]
                }
            ]
        }

        result = await execute_tool(
            mock_service,
            "read_formulas",
            {"spreadsheet_id": spreadsheet_id, "range": "Sheet1!A1:B2"},
        )

        assert "formulas" in result
        assert result["range"] == "Sheet1!A1:B2"
        assert len(result["formulas"]) == 2
        assert result["formulas"][0][0] == "=SUM(A1:A5)"

    @pytest.mark.asyncio
    async def test_write_formulas(self, mock_service, spreadsheet_id):
        """Test writing formulas to cells."""
        mock_service.execute.return_value = {
            "updatedRange": "Sheet1!C1:C3",
            "updatedRows": 3,
            "updatedCells": 3,
        }

        result = await execute_tool(
            mock_service,
            "write_formulas",
            {
                "spreadsheet_id": spreadsheet_id,
                "range": "Sheet1!C1:C3",
                "formulas": [["=SUM(A1:B1)"], ["=SUM(A2:B2)"], ["=SUM(A3:B3)"]],
            },
        )

        assert result["updated_range"] == "Sheet1!C1:C3"
        assert result["updated_rows"] == 3
        assert result["updated_cells"] == 3
        mock_service.values().update.assert_called_once()


class TestNamedRangeTools:
    """Tests for named range operations."""

    @pytest.mark.asyncio
    async def test_create_named_range(self, mock_service, spreadsheet_id, sheet_id):
        """Test creating a named range."""
        mock_service.execute.return_value = {
            "replies": [
                {
                    "addNamedRange": {
                        "namedRange": {"namedRangeId": "range_123", "name": "SalesData"}
                    }
                }
            ]
        }

        result = await execute_tool(
            mock_service,
            "create_named_range",
            {
                "spreadsheet_id": spreadsheet_id,
                "name": "SalesData",
                "sheet_id": sheet_id,
                "start_row": 0,
                "end_row": 10,
                "start_column": 0,
                "end_column": 5,
            },
        )

        assert result["named_range_id"] == "range_123"
        assert result["name"] == "SalesData"
        mock_service.batchUpdate.assert_called_once()

    @pytest.mark.asyncio
    async def test_list_named_ranges(self, mock_service, spreadsheet_id):
        """Test listing named ranges."""
        mock_service.execute.return_value = {
            "namedRanges": [
                {"namedRangeId": "range_1", "name": "SalesData", "range": {"sheetId": 0}},
                {"namedRangeId": "range_2", "name": "Expenses", "range": {"sheetId": 1}},
            ]
        }

        result = await execute_tool(
            mock_service, "list_named_ranges", {"spreadsheet_id": spreadsheet_id}
        )

        assert "named_ranges" in result
        assert len(result["named_ranges"]) == 2
        assert result["named_ranges"][0]["name"] == "SalesData"
        assert result["named_ranges"][1]["id"] == "range_2"

    @pytest.mark.asyncio
    async def test_delete_named_range(self, mock_service, spreadsheet_id):
        """Test deleting a named range."""
        mock_service.execute.return_value = {}

        result = await execute_tool(
            mock_service,
            "delete_named_range",
            {"spreadsheet_id": spreadsheet_id, "named_range_id": "range_123"},
        )

        assert result["deleted"] is True
        assert result["named_range_id"] == "range_123"


class TestAdvancedFormatting:
    """Tests for advanced cell formatting."""

    @pytest.mark.asyncio
    async def test_format_cells_advanced_alignment(self, mock_service, spreadsheet_id, sheet_id):
        """Test advanced formatting with alignment."""
        mock_service.execute.return_value = {}

        result = await execute_tool(
            mock_service,
            "format_cells_advanced",
            {
                "spreadsheet_id": spreadsheet_id,
                "sheet_id": sheet_id,
                "start_row": 0,
                "end_row": 1,
                "start_column": 0,
                "end_column": 5,
                "horizontal_alignment": "CENTER",
                "vertical_alignment": "MIDDLE",
            },
        )

        assert result["formatted"] is True
        mock_service.batchUpdate.assert_called_once()

    @pytest.mark.asyncio
    async def test_format_cells_advanced_fonts(self, mock_service, spreadsheet_id, sheet_id):
        """Test advanced formatting with fonts."""
        mock_service.execute.return_value = {}

        result = await execute_tool(
            mock_service,
            "format_cells_advanced",
            {
                "spreadsheet_id": spreadsheet_id,
                "sheet_id": sheet_id,
                "start_row": 0,
                "end_row": 1,
                "start_column": 0,
                "end_column": 3,
                "font_size": 14,
                "font_family": "Arial",
                "text_color": {"red": 0, "green": 0, "blue": 1},
            },
        )

        assert result["formatted"] is True

    @pytest.mark.asyncio
    async def test_format_cells_advanced_borders(self, mock_service, spreadsheet_id, sheet_id):
        """Test advanced formatting with borders."""
        mock_service.execute.return_value = {}

        result = await execute_tool(
            mock_service,
            "format_cells_advanced",
            {
                "spreadsheet_id": spreadsheet_id,
                "sheet_id": sheet_id,
                "start_row": 0,
                "end_row": 5,
                "start_column": 0,
                "end_column": 5,
                "border_top": {"style": "SOLID", "color": {"red": 0, "green": 0, "blue": 0}},
                "border_bottom": {
                    "style": "DOUBLE",
                    "color": {"red": 0.5, "green": 0.5, "blue": 0.5},
                },
            },
        )

        assert result["formatted"] is True

    @pytest.mark.asyncio
    async def test_format_cells_advanced_number_format(
        self, mock_service, spreadsheet_id, sheet_id
    ):
        """Test advanced formatting with number formats."""
        mock_service.execute.return_value = {}

        result = await execute_tool(
            mock_service,
            "format_cells_advanced",
            {
                "spreadsheet_id": spreadsheet_id,
                "sheet_id": sheet_id,
                "start_row": 1,
                "end_row": 10,
                "start_column": 2,
                "end_column": 3,
                "number_format": "$#,##0.00",
            },
        )

        assert result["formatted"] is True


class TestDataValidation:
    """Tests for data validation tools."""

    @pytest.mark.asyncio
    async def test_set_data_validation_list(self, mock_service, spreadsheet_id, sheet_id):
        """Test setting data validation with dropdown list."""
        mock_service.execute.return_value = {}

        result = await execute_tool(
            mock_service,
            "set_data_validation",
            {
                "spreadsheet_id": spreadsheet_id,
                "sheet_id": sheet_id,
                "start_row": 1,
                "end_row": 100,
                "start_column": 2,
                "end_column": 3,
                "validation_type": "ONE_OF_LIST",
                "values": ["Option A", "Option B", "Option C"],
                "show_dropdown": True,
                "strict": True,
            },
        )

        assert result["validation_set"] is True
        mock_service.batchUpdate.assert_called_once()

    @pytest.mark.asyncio
    async def test_set_data_validation_number_between(self, mock_service, spreadsheet_id, sheet_id):
        """Test setting data validation with number range."""
        mock_service.execute.return_value = {}

        result = await execute_tool(
            mock_service,
            "set_data_validation",
            {
                "spreadsheet_id": spreadsheet_id,
                "sheet_id": sheet_id,
                "start_row": 0,
                "end_row": 50,
                "start_column": 3,
                "end_column": 4,
                "validation_type": "NUMBER_BETWEEN",
                "min_value": "0",
                "max_value": "100",
            },
        )

        assert result["validation_set"] is True

    @pytest.mark.asyncio
    async def test_set_data_validation_date_between(self, mock_service, spreadsheet_id, sheet_id):
        """Test setting data validation with date range."""
        mock_service.execute.return_value = {}

        result = await execute_tool(
            mock_service,
            "set_data_validation",
            {
                "spreadsheet_id": spreadsheet_id,
                "sheet_id": sheet_id,
                "start_row": 0,
                "end_row": 100,
                "start_column": 4,
                "end_column": 5,
                "validation_type": "DATE_BETWEEN",
                "min_value": "2024-01-01",
                "max_value": "2024-12-31",
            },
        )

        assert result["validation_set"] is True


class TestDimensionOperations:
    """Tests for column/row operations."""

    @pytest.mark.asyncio
    async def test_insert_dimension_rows(self, mock_service, spreadsheet_id, sheet_id):
        """Test inserting rows."""
        mock_service.execute.return_value = {}

        result = await execute_tool(
            mock_service,
            "insert_dimension",
            {
                "spreadsheet_id": spreadsheet_id,
                "sheet_id": sheet_id,
                "dimension": "ROWS",
                "start_index": 5,
                "end_index": 10,
            },
        )

        assert result["inserted"] is True
        assert result["dimension"] == "ROWS"
        assert result["count"] == 5

    @pytest.mark.asyncio
    async def test_insert_dimension_columns(self, mock_service, spreadsheet_id, sheet_id):
        """Test inserting columns."""
        mock_service.execute.return_value = {}

        result = await execute_tool(
            mock_service,
            "insert_dimension",
            {
                "spreadsheet_id": spreadsheet_id,
                "sheet_id": sheet_id,
                "dimension": "COLUMNS",
                "start_index": 2,
                "end_index": 5,
            },
        )

        assert result["inserted"] is True
        assert result["dimension"] == "COLUMNS"
        assert result["count"] == 3

    @pytest.mark.asyncio
    async def test_delete_dimension_rows(self, mock_service, spreadsheet_id, sheet_id):
        """Test deleting rows."""
        mock_service.execute.return_value = {}

        result = await execute_tool(
            mock_service,
            "delete_dimension",
            {
                "spreadsheet_id": spreadsheet_id,
                "sheet_id": sheet_id,
                "dimension": "ROWS",
                "start_index": 10,
                "end_index": 15,
            },
        )

        assert result["deleted"] is True
        assert result["count"] == 5

    @pytest.mark.asyncio
    async def test_delete_dimension_columns(self, mock_service, spreadsheet_id, sheet_id):
        """Test deleting columns."""
        mock_service.execute.return_value = {}

        result = await execute_tool(
            mock_service,
            "delete_dimension",
            {
                "spreadsheet_id": spreadsheet_id,
                "sheet_id": sheet_id,
                "dimension": "COLUMNS",
                "start_index": 3,
                "end_index": 6,
            },
        )

        assert result["deleted"] is True
        assert result["count"] == 3

    @pytest.mark.asyncio
    async def test_auto_resize_dimensions(self, mock_service, spreadsheet_id, sheet_id):
        """Test auto-resizing dimensions."""
        mock_service.execute.return_value = {}

        result = await execute_tool(
            mock_service,
            "auto_resize_dimensions",
            {
                "spreadsheet_id": spreadsheet_id,
                "sheet_id": sheet_id,
                "dimension": "COLUMNS",
                "start_index": 0,
                "end_index": 10,
            },
        )

        assert result["resized"] is True


class TestAdvancedOperations:
    """Tests for advanced operations."""

    @pytest.mark.asyncio
    async def test_find_replace(self, mock_service, spreadsheet_id, sheet_id):
        """Test find and replace."""
        mock_service.execute.return_value = {
            "replies": [{"findReplace": {"occurrencesChanged": 5}}]
        }

        result = await execute_tool(
            mock_service,
            "find_replace",
            {
                "spreadsheet_id": spreadsheet_id,
                "sheet_id": sheet_id,
                "find": "old text",
                "replace": "new text",
                "match_case": False,
                "match_entire_cell": False,
            },
        )

        assert result["occurrences_changed"] == 5
        assert result["find"] == "old text"
        assert result["replace"] == "new text"

    @pytest.mark.asyncio
    async def test_find_replace_all_sheets(self, mock_service, spreadsheet_id):
        """Test find and replace across all sheets."""
        mock_service.execute.return_value = {
            "replies": [{"findReplace": {"occurrencesChanged": 12}}]
        }

        result = await execute_tool(
            mock_service,
            "find_replace",
            {
                "spreadsheet_id": spreadsheet_id,
                "find": "TODO",
                "replace": "DONE",
                "match_case": True,
            },
        )

        assert result["occurrences_changed"] == 12

    @pytest.mark.asyncio
    async def test_duplicate_sheet(self, mock_service, spreadsheet_id):
        """Test duplicating a sheet."""
        mock_service.execute.return_value = {
            "replies": [
                {"duplicateSheet": {"properties": {"sheetId": 123, "title": "Copy of Sheet1"}}}
            ]
        }

        result = await execute_tool(
            mock_service,
            "duplicate_sheet",
            {
                "spreadsheet_id": spreadsheet_id,
                "source_sheet_id": 0,
                "new_sheet_name": "Copy of Sheet1",
            },
        )

        assert result["sheet_id"] == 123
        assert result["title"] == "Copy of Sheet1"

    @pytest.mark.asyncio
    async def test_sort_range_single_column(self, mock_service, spreadsheet_id, sheet_id):
        """Test sorting by single column."""
        mock_service.execute.return_value = {}

        result = await execute_tool(
            mock_service,
            "sort_range",
            {
                "spreadsheet_id": spreadsheet_id,
                "sheet_id": sheet_id,
                "start_row": 1,
                "end_row": 100,
                "start_column": 0,
                "end_column": 5,
                "sort_specs": [{"dimension_index": 0, "ascending": True}],
            },
        )

        assert result["sorted"] is True

    @pytest.mark.asyncio
    async def test_sort_range_multiple_columns(self, mock_service, spreadsheet_id, sheet_id):
        """Test sorting by multiple columns."""
        mock_service.execute.return_value = {}

        result = await execute_tool(
            mock_service,
            "sort_range",
            {
                "spreadsheet_id": spreadsheet_id,
                "sheet_id": sheet_id,
                "start_row": 0,
                "end_row": 50,
                "start_column": 0,
                "end_column": 4,
                "sort_specs": [
                    {"dimension_index": 0, "ascending": True},
                    {"dimension_index": 2, "ascending": False},
                ],
            },
        )

        assert result["sorted"] is True

    @pytest.mark.asyncio
    async def test_merge_cells(self, mock_service, spreadsheet_id, sheet_id):
        """Test merging cells."""
        mock_service.execute.return_value = {}

        result = await execute_tool(
            mock_service,
            "merge_cells",
            {
                "spreadsheet_id": spreadsheet_id,
                "sheet_id": sheet_id,
                "start_row": 0,
                "end_row": 1,
                "start_column": 0,
                "end_column": 3,
                "merge_type": "MERGE_ALL",
            },
        )

        assert result["merged"] is True

    @pytest.mark.asyncio
    async def test_merge_cells_by_columns(self, mock_service, spreadsheet_id, sheet_id):
        """Test merging cells by columns."""
        mock_service.execute.return_value = {}

        result = await execute_tool(
            mock_service,
            "merge_cells",
            {
                "spreadsheet_id": spreadsheet_id,
                "sheet_id": sheet_id,
                "start_row": 0,
                "end_row": 5,
                "start_column": 0,
                "end_column": 1,
                "merge_type": "MERGE_COLUMNS",
            },
        )

        assert result["merged"] is True

    @pytest.mark.asyncio
    async def test_unmerge_cells(self, mock_service, spreadsheet_id, sheet_id):
        """Test unmerging cells."""
        mock_service.execute.return_value = {}

        result = await execute_tool(
            mock_service,
            "unmerge_cells",
            {
                "spreadsheet_id": spreadsheet_id,
                "sheet_id": sheet_id,
                "start_row": 0,
                "end_row": 1,
                "start_column": 0,
                "end_column": 3,
            },
        )

        assert result["unmerged"] is True
