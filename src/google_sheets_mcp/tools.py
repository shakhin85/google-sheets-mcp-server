"""Google Sheets tools definitions and execution."""

from typing import Any

from mcp.types import Tool


def get_tools() -> list[Tool]:
    """Return list of available Google Sheets tools."""
    return [
        Tool(
            name="create_spreadsheet",
            description="Create a new Google Spreadsheet",
            inputSchema={
                "type": "object",
                "properties": {
                    "title": {"type": "string", "description": "Title of the new spreadsheet"},
                    "sheets": {
                        "type": "array",
                        "items": {"type": "string"},
                        "description": "List of sheet names to create (optional)",
                    },
                },
                "required": ["title"],
            },
        ),
        Tool(
            name="get_spreadsheet",
            description="Get metadata about a spreadsheet including all sheet names",
            inputSchema={
                "type": "object",
                "properties": {
                    "spreadsheet_id": {"type": "string", "description": "The ID of the spreadsheet"}
                },
                "required": ["spreadsheet_id"],
            },
        ),
        Tool(
            name="read_range",
            description="Read data from a range of cells in a spreadsheet",
            inputSchema={
                "type": "object",
                "properties": {
                    "spreadsheet_id": {
                        "type": "string",
                        "description": "The ID of the spreadsheet",
                    },
                    "range": {
                        "type": "string",
                        "description": "The A1 notation range to read (e.g., 'Sheet1!A1:D10')",
                    },
                },
                "required": ["spreadsheet_id", "range"],
            },
        ),
        Tool(
            name="write_range",
            description="Write data to a range of cells in a spreadsheet",
            inputSchema={
                "type": "object",
                "properties": {
                    "spreadsheet_id": {
                        "type": "string",
                        "description": "The ID of the spreadsheet",
                    },
                    "range": {
                        "type": "string",
                        "description": "The A1 notation range to write (e.g., 'Sheet1!A1:D10')",
                    },
                    "values": {
                        "type": "array",
                        "items": {"type": "array", "items": {}},
                        "description": "2D array of values to write",
                    },
                },
                "required": ["spreadsheet_id", "range", "values"],
            },
        ),
        Tool(
            name="append_rows",
            description="Append rows to the end of a sheet",
            inputSchema={
                "type": "object",
                "properties": {
                    "spreadsheet_id": {
                        "type": "string",
                        "description": "The ID of the spreadsheet",
                    },
                    "range": {
                        "type": "string",
                        "description": "The A1 notation of the range to append to (e.g., 'Sheet1!A:D')",
                    },
                    "values": {
                        "type": "array",
                        "items": {"type": "array", "items": {}},
                        "description": "2D array of rows to append",
                    },
                },
                "required": ["spreadsheet_id", "range", "values"],
            },
        ),
        Tool(
            name="clear_range",
            description="Clear values from a range of cells",
            inputSchema={
                "type": "object",
                "properties": {
                    "spreadsheet_id": {
                        "type": "string",
                        "description": "The ID of the spreadsheet",
                    },
                    "range": {
                        "type": "string",
                        "description": "The A1 notation range to clear (e.g., 'Sheet1!A1:D10')",
                    },
                },
                "required": ["spreadsheet_id", "range"],
            },
        ),
        Tool(
            name="add_sheet",
            description="Add a new sheet to an existing spreadsheet",
            inputSchema={
                "type": "object",
                "properties": {
                    "spreadsheet_id": {
                        "type": "string",
                        "description": "The ID of the spreadsheet",
                    },
                    "title": {"type": "string", "description": "Title of the new sheet"},
                },
                "required": ["spreadsheet_id", "title"],
            },
        ),
        Tool(
            name="delete_sheet",
            description="Delete a sheet from a spreadsheet",
            inputSchema={
                "type": "object",
                "properties": {
                    "spreadsheet_id": {
                        "type": "string",
                        "description": "The ID of the spreadsheet",
                    },
                    "sheet_id": {
                        "type": "integer",
                        "description": "The ID of the sheet to delete (get from get_spreadsheet)",
                    },
                },
                "required": ["spreadsheet_id", "sheet_id"],
            },
        ),
        Tool(
            name="format_cells",
            description="Apply formatting to a range of cells",
            inputSchema={
                "type": "object",
                "properties": {
                    "spreadsheet_id": {
                        "type": "string",
                        "description": "The ID of the spreadsheet",
                    },
                    "sheet_id": {"type": "integer", "description": "The ID of the sheet"},
                    "start_row": {"type": "integer", "description": "Starting row index (0-based)"},
                    "end_row": {"type": "integer", "description": "Ending row index (exclusive)"},
                    "start_column": {
                        "type": "integer",
                        "description": "Starting column index (0-based)",
                    },
                    "end_column": {
                        "type": "integer",
                        "description": "Ending column index (exclusive)",
                    },
                    "bold": {"type": "boolean", "description": "Make text bold"},
                    "italic": {"type": "boolean", "description": "Make text italic"},
                    "background_color": {
                        "type": "object",
                        "properties": {
                            "red": {"type": "number"},
                            "green": {"type": "number"},
                            "blue": {"type": "number"},
                        },
                        "description": "Background color (RGB values 0-1)",
                    },
                },
                "required": [
                    "spreadsheet_id",
                    "sheet_id",
                    "start_row",
                    "end_row",
                    "start_column",
                    "end_column",
                ],
            },
        ),
        Tool(
            name="batch_update",
            description="Perform multiple updates in a single request",
            inputSchema={
                "type": "object",
                "properties": {
                    "spreadsheet_id": {
                        "type": "string",
                        "description": "The ID of the spreadsheet",
                    },
                    "data": {
                        "type": "array",
                        "items": {
                            "type": "object",
                            "properties": {
                                "range": {"type": "string"},
                                "values": {"type": "array", "items": {"type": "array"}},
                            },
                        },
                        "description": "Array of {range, values} objects",
                    },
                },
                "required": ["spreadsheet_id", "data"],
            },
        ),
        Tool(
            name="read_formulas",
            description="Read formulas from cells (not just their calculated values)",
            inputSchema={
                "type": "object",
                "properties": {
                    "spreadsheet_id": {
                        "type": "string",
                        "description": "The ID of the spreadsheet",
                    },
                    "range": {
                        "type": "string",
                        "description": "The A1 notation range to read formulas from",
                    },
                },
                "required": ["spreadsheet_id", "range"],
            },
        ),
        Tool(
            name="write_formulas",
            description="Write formulas to cells",
            inputSchema={
                "type": "object",
                "properties": {
                    "spreadsheet_id": {
                        "type": "string",
                        "description": "The ID of the spreadsheet",
                    },
                    "range": {
                        "type": "string",
                        "description": "The A1 notation range to write formulas to",
                    },
                    "formulas": {
                        "type": "array",
                        "items": {"type": "array", "items": {"type": "string"}},
                        "description": "2D array of formulas (e.g., [['=SUM(A1:A5)', '=AVERAGE(B1:B5)']])",
                    },
                },
                "required": ["spreadsheet_id", "range", "formulas"],
            },
        ),
        Tool(
            name="create_named_range",
            description="Create a named range in the spreadsheet",
            inputSchema={
                "type": "object",
                "properties": {
                    "spreadsheet_id": {
                        "type": "string",
                        "description": "The ID of the spreadsheet",
                    },
                    "name": {"type": "string", "description": "Name for the range"},
                    "sheet_id": {"type": "integer", "description": "The ID of the sheet"},
                    "start_row": {"type": "integer", "description": "Starting row index (0-based)"},
                    "end_row": {"type": "integer", "description": "Ending row index (exclusive)"},
                    "start_column": {
                        "type": "integer",
                        "description": "Starting column index (0-based)",
                    },
                    "end_column": {
                        "type": "integer",
                        "description": "Ending column index (exclusive)",
                    },
                },
                "required": [
                    "spreadsheet_id",
                    "name",
                    "sheet_id",
                    "start_row",
                    "end_row",
                    "start_column",
                    "end_column",
                ],
            },
        ),
        Tool(
            name="list_named_ranges",
            description="List all named ranges in a spreadsheet",
            inputSchema={
                "type": "object",
                "properties": {
                    "spreadsheet_id": {"type": "string", "description": "The ID of the spreadsheet"}
                },
                "required": ["spreadsheet_id"],
            },
        ),
        Tool(
            name="delete_named_range",
            description="Delete a named range",
            inputSchema={
                "type": "object",
                "properties": {
                    "spreadsheet_id": {
                        "type": "string",
                        "description": "The ID of the spreadsheet",
                    },
                    "named_range_id": {
                        "type": "string",
                        "description": "The ID of the named range to delete",
                    },
                },
                "required": ["spreadsheet_id", "named_range_id"],
            },
        ),
        Tool(
            name="format_cells_advanced",
            description="Apply advanced formatting including alignment, fonts, borders, and number formats",
            inputSchema={
                "type": "object",
                "properties": {
                    "spreadsheet_id": {
                        "type": "string",
                        "description": "The ID of the spreadsheet",
                    },
                    "sheet_id": {"type": "integer", "description": "The ID of the sheet"},
                    "start_row": {"type": "integer", "description": "Starting row index (0-based)"},
                    "end_row": {"type": "integer", "description": "Ending row index (exclusive)"},
                    "start_column": {
                        "type": "integer",
                        "description": "Starting column index (0-based)",
                    },
                    "end_column": {
                        "type": "integer",
                        "description": "Ending column index (exclusive)",
                    },
                    "horizontal_alignment": {
                        "type": "string",
                        "enum": ["LEFT", "CENTER", "RIGHT"],
                        "description": "Horizontal text alignment",
                    },
                    "vertical_alignment": {
                        "type": "string",
                        "enum": ["TOP", "MIDDLE", "BOTTOM"],
                        "description": "Vertical text alignment",
                    },
                    "font_size": {"type": "integer", "description": "Font size in points"},
                    "font_family": {"type": "string", "description": "Font family name"},
                    "text_color": {
                        "type": "object",
                        "properties": {
                            "red": {"type": "number"},
                            "green": {"type": "number"},
                            "blue": {"type": "number"},
                        },
                        "description": "Text color (RGB values 0-1)",
                    },
                    "number_format": {
                        "type": "string",
                        "description": "Number format pattern (e.g., '$#,##0.00', '0.00%', 'yyyy-mm-dd')",
                    },
                    "wrap_strategy": {
                        "type": "string",
                        "enum": ["OVERFLOW_CELL", "LEGACY_WRAP", "CLIP", "WRAP"],
                        "description": "Text wrapping strategy",
                    },
                    "border_top": {
                        "type": "object",
                        "properties": {
                            "style": {
                                "type": "string",
                                "enum": ["SOLID", "DASHED", "DOTTED", "DOUBLE"],
                            },
                            "color": {
                                "type": "object",
                                "properties": {
                                    "red": {"type": "number"},
                                    "green": {"type": "number"},
                                    "blue": {"type": "number"},
                                },
                            },
                        },
                    },
                    "border_bottom": {
                        "type": "object",
                        "properties": {
                            "style": {
                                "type": "string",
                                "enum": ["SOLID", "DASHED", "DOTTED", "DOUBLE"],
                            },
                            "color": {
                                "type": "object",
                                "properties": {
                                    "red": {"type": "number"},
                                    "green": {"type": "number"},
                                    "blue": {"type": "number"},
                                },
                            },
                        },
                    },
                    "border_left": {
                        "type": "object",
                        "properties": {
                            "style": {
                                "type": "string",
                                "enum": ["SOLID", "DASHED", "DOTTED", "DOUBLE"],
                            },
                            "color": {
                                "type": "object",
                                "properties": {
                                    "red": {"type": "number"},
                                    "green": {"type": "number"},
                                    "blue": {"type": "number"},
                                },
                            },
                        },
                    },
                    "border_right": {
                        "type": "object",
                        "properties": {
                            "style": {
                                "type": "string",
                                "enum": ["SOLID", "DASHED", "DOTTED", "DOUBLE"],
                            },
                            "color": {
                                "type": "object",
                                "properties": {
                                    "red": {"type": "number"},
                                    "green": {"type": "number"},
                                    "blue": {"type": "number"},
                                },
                            },
                        },
                    },
                },
                "required": [
                    "spreadsheet_id",
                    "sheet_id",
                    "start_row",
                    "end_row",
                    "start_column",
                    "end_column",
                ],
            },
        ),
        Tool(
            name="set_data_validation",
            description="Set data validation rules for cells (e.g., dropdown lists, number ranges)",
            inputSchema={
                "type": "object",
                "properties": {
                    "spreadsheet_id": {
                        "type": "string",
                        "description": "The ID of the spreadsheet",
                    },
                    "sheet_id": {"type": "integer", "description": "The ID of the sheet"},
                    "start_row": {"type": "integer", "description": "Starting row index (0-based)"},
                    "end_row": {"type": "integer", "description": "Ending row index (exclusive)"},
                    "start_column": {
                        "type": "integer",
                        "description": "Starting column index (0-based)",
                    },
                    "end_column": {
                        "type": "integer",
                        "description": "Ending column index (exclusive)",
                    },
                    "validation_type": {
                        "type": "string",
                        "enum": [
                            "ONE_OF_LIST",
                            "ONE_OF_RANGE",
                            "NUMBER_GREATER",
                            "NUMBER_LESS",
                            "NUMBER_BETWEEN",
                            "TEXT_CONTAINS",
                            "DATE_BETWEEN",
                        ],
                        "description": "Type of validation",
                    },
                    "values": {
                        "type": "array",
                        "items": {"type": "string"},
                        "description": "List of valid values (for ONE_OF_LIST)",
                    },
                    "min_value": {
                        "type": "string",
                        "description": "Minimum value (for NUMBER_GREATER, NUMBER_BETWEEN, DATE_BETWEEN)",
                    },
                    "max_value": {
                        "type": "string",
                        "description": "Maximum value (for NUMBER_LESS, NUMBER_BETWEEN, DATE_BETWEEN)",
                    },
                    "show_dropdown": {
                        "type": "boolean",
                        "description": "Whether to show dropdown for list validation",
                    },
                    "strict": {"type": "boolean", "description": "Whether to reject invalid input"},
                },
                "required": [
                    "spreadsheet_id",
                    "sheet_id",
                    "start_row",
                    "end_row",
                    "start_column",
                    "end_column",
                    "validation_type",
                ],
            },
        ),
        Tool(
            name="insert_dimension",
            description="Insert columns or rows",
            inputSchema={
                "type": "object",
                "properties": {
                    "spreadsheet_id": {
                        "type": "string",
                        "description": "The ID of the spreadsheet",
                    },
                    "sheet_id": {"type": "integer", "description": "The ID of the sheet"},
                    "dimension": {
                        "type": "string",
                        "enum": ["ROWS", "COLUMNS"],
                        "description": "Whether to insert rows or columns",
                    },
                    "start_index": {
                        "type": "integer",
                        "description": "Starting index (0-based) where to insert",
                    },
                    "end_index": {
                        "type": "integer",
                        "description": "Ending index (exclusive) - number of rows/columns to insert",
                    },
                },
                "required": ["spreadsheet_id", "sheet_id", "dimension", "start_index", "end_index"],
            },
        ),
        Tool(
            name="delete_dimension",
            description="Delete columns or rows",
            inputSchema={
                "type": "object",
                "properties": {
                    "spreadsheet_id": {
                        "type": "string",
                        "description": "The ID of the spreadsheet",
                    },
                    "sheet_id": {"type": "integer", "description": "The ID of the sheet"},
                    "dimension": {
                        "type": "string",
                        "enum": ["ROWS", "COLUMNS"],
                        "description": "Whether to delete rows or columns",
                    },
                    "start_index": {
                        "type": "integer",
                        "description": "Starting index (0-based) to delete",
                    },
                    "end_index": {"type": "integer", "description": "Ending index (exclusive)"},
                },
                "required": ["spreadsheet_id", "sheet_id", "dimension", "start_index", "end_index"],
            },
        ),
        Tool(
            name="auto_resize_dimensions",
            description="Auto-resize columns or rows to fit content",
            inputSchema={
                "type": "object",
                "properties": {
                    "spreadsheet_id": {
                        "type": "string",
                        "description": "The ID of the spreadsheet",
                    },
                    "sheet_id": {"type": "integer", "description": "The ID of the sheet"},
                    "dimension": {
                        "type": "string",
                        "enum": ["ROWS", "COLUMNS"],
                        "description": "Whether to resize rows or columns",
                    },
                    "start_index": {"type": "integer", "description": "Starting index (0-based)"},
                    "end_index": {"type": "integer", "description": "Ending index (exclusive)"},
                },
                "required": ["spreadsheet_id", "sheet_id", "dimension", "start_index", "end_index"],
            },
        ),
        Tool(
            name="find_replace",
            description="Find and replace text in a sheet",
            inputSchema={
                "type": "object",
                "properties": {
                    "spreadsheet_id": {
                        "type": "string",
                        "description": "The ID of the spreadsheet",
                    },
                    "sheet_id": {
                        "type": "integer",
                        "description": "The ID of the sheet (optional, searches all sheets if not provided)",
                    },
                    "find": {"type": "string", "description": "Text to find"},
                    "replace": {"type": "string", "description": "Text to replace with"},
                    "match_case": {"type": "boolean", "description": "Whether to match case"},
                    "match_entire_cell": {
                        "type": "boolean",
                        "description": "Whether to match entire cell content",
                    },
                    "search_formulas": {
                        "type": "boolean",
                        "description": "Whether to search in formulas",
                    },
                },
                "required": ["spreadsheet_id", "find", "replace"],
            },
        ),
        Tool(
            name="duplicate_sheet",
            description="Duplicate an existing sheet",
            inputSchema={
                "type": "object",
                "properties": {
                    "spreadsheet_id": {
                        "type": "string",
                        "description": "The ID of the spreadsheet",
                    },
                    "source_sheet_id": {
                        "type": "integer",
                        "description": "The ID of the sheet to duplicate",
                    },
                    "new_sheet_name": {
                        "type": "string",
                        "description": "Name for the duplicated sheet",
                    },
                },
                "required": ["spreadsheet_id", "source_sheet_id"],
            },
        ),
        Tool(
            name="sort_range",
            description="Sort a range by one or more columns",
            inputSchema={
                "type": "object",
                "properties": {
                    "spreadsheet_id": {
                        "type": "string",
                        "description": "The ID of the spreadsheet",
                    },
                    "sheet_id": {"type": "integer", "description": "The ID of the sheet"},
                    "start_row": {"type": "integer", "description": "Starting row index (0-based)"},
                    "end_row": {"type": "integer", "description": "Ending row index (exclusive)"},
                    "start_column": {
                        "type": "integer",
                        "description": "Starting column index (0-based)",
                    },
                    "end_column": {
                        "type": "integer",
                        "description": "Ending column index (exclusive)",
                    },
                    "sort_specs": {
                        "type": "array",
                        "items": {
                            "type": "object",
                            "properties": {
                                "dimension_index": {
                                    "type": "integer",
                                    "description": "Column index to sort by",
                                },
                                "ascending": {
                                    "type": "boolean",
                                    "description": "Sort ascending or descending",
                                },
                            },
                        },
                        "description": "Array of sort specifications",
                    },
                },
                "required": [
                    "spreadsheet_id",
                    "sheet_id",
                    "start_row",
                    "end_row",
                    "start_column",
                    "end_column",
                    "sort_specs",
                ],
            },
        ),
        Tool(
            name="merge_cells",
            description="Merge cells in a range",
            inputSchema={
                "type": "object",
                "properties": {
                    "spreadsheet_id": {
                        "type": "string",
                        "description": "The ID of the spreadsheet",
                    },
                    "sheet_id": {"type": "integer", "description": "The ID of the sheet"},
                    "start_row": {"type": "integer", "description": "Starting row index (0-based)"},
                    "end_row": {"type": "integer", "description": "Ending row index (exclusive)"},
                    "start_column": {
                        "type": "integer",
                        "description": "Starting column index (0-based)",
                    },
                    "end_column": {
                        "type": "integer",
                        "description": "Ending column index (exclusive)",
                    },
                    "merge_type": {
                        "type": "string",
                        "enum": ["MERGE_ALL", "MERGE_COLUMNS", "MERGE_ROWS"],
                        "description": "How to merge the cells",
                    },
                },
                "required": [
                    "spreadsheet_id",
                    "sheet_id",
                    "start_row",
                    "end_row",
                    "start_column",
                    "end_column",
                    "merge_type",
                ],
            },
        ),
        Tool(
            name="unmerge_cells",
            description="Unmerge cells in a range",
            inputSchema={
                "type": "object",
                "properties": {
                    "spreadsheet_id": {
                        "type": "string",
                        "description": "The ID of the spreadsheet",
                    },
                    "sheet_id": {"type": "integer", "description": "The ID of the sheet"},
                    "start_row": {"type": "integer", "description": "Starting row index (0-based)"},
                    "end_row": {"type": "integer", "description": "Ending row index (exclusive)"},
                    "start_column": {
                        "type": "integer",
                        "description": "Starting column index (0-based)",
                    },
                    "end_column": {
                        "type": "integer",
                        "description": "Ending column index (exclusive)",
                    },
                },
                "required": [
                    "spreadsheet_id",
                    "sheet_id",
                    "start_row",
                    "end_row",
                    "start_column",
                    "end_column",
                ],
            },
        ),
        Tool(
            name="create_chart",
            description="Create a chart in a spreadsheet",
            inputSchema={
                "type": "object",
                "properties": {
                    "spreadsheet_id": {
                        "type": "string",
                        "description": "The ID of the spreadsheet",
                    },
                    "sheet_id": {"type": "integer", "description": "The ID of the sheet"},
                    "chart_type": {
                        "type": "string",
                        "enum": ["LINE", "AREA", "BAR", "COLUMN", "PIE", "SCATTER", "COMBO"],
                        "description": "Type of chart to create",
                    },
                    "title": {"type": "string", "description": "Chart title"},
                    "data_range": {
                        "type": "object",
                        "properties": {
                            "sheet_id": {"type": "integer"},
                            "start_row": {"type": "integer"},
                            "end_row": {"type": "integer"},
                            "start_column": {"type": "integer"},
                            "end_column": {"type": "integer"},
                        },
                        "description": "Range containing the data to chart",
                    },
                    "position": {
                        "type": "object",
                        "properties": {
                            "overlay_position": {
                                "type": "object",
                                "properties": {
                                    "anchor_cell": {
                                        "type": "object",
                                        "properties": {
                                            "sheet_id": {"type": "integer"},
                                            "row_index": {"type": "integer"},
                                            "column_index": {"type": "integer"},
                                        },
                                    },
                                },
                            },
                        },
                        "description": "Position of the chart on the sheet (optional)",
                    },
                    "legend_position": {
                        "type": "string",
                        "enum": ["BOTTOM_LEGEND", "LEFT_LEGEND", "RIGHT_LEGEND", "TOP_LEGEND", "NO_LEGEND"],
                        "description": "Position of the chart legend (optional, defaults to RIGHT_LEGEND)",
                    },
                },
                "required": ["spreadsheet_id", "sheet_id", "chart_type", "data_range"],
            },
        ),
        Tool(
            name="update_chart",
            description="Update an existing chart in a spreadsheet",
            inputSchema={
                "type": "object",
                "properties": {
                    "spreadsheet_id": {
                        "type": "string",
                        "description": "The ID of the spreadsheet",
                    },
                    "chart_id": {"type": "integer", "description": "The ID of the chart to update"},
                    "title": {"type": "string", "description": "New chart title (optional)"},
                    "chart_type": {
                        "type": "string",
                        "enum": ["LINE", "AREA", "BAR", "COLUMN", "PIE", "SCATTER", "COMBO"],
                        "description": "New chart type (optional)",
                    },
                    "data_range": {
                        "type": "object",
                        "properties": {
                            "sheet_id": {"type": "integer"},
                            "start_row": {"type": "integer"},
                            "end_row": {"type": "integer"},
                            "start_column": {"type": "integer"},
                            "end_column": {"type": "integer"},
                        },
                        "description": "New data range (optional)",
                    },
                    "legend_position": {
                        "type": "string",
                        "enum": ["BOTTOM_LEGEND", "LEFT_LEGEND", "RIGHT_LEGEND", "TOP_LEGEND", "NO_LEGEND"],
                        "description": "New legend position (optional)",
                    },
                },
                "required": ["spreadsheet_id", "chart_id"],
            },
        ),
        Tool(
            name="delete_chart",
            description="Delete a chart from a spreadsheet",
            inputSchema={
                "type": "object",
                "properties": {
                    "spreadsheet_id": {
                        "type": "string",
                        "description": "The ID of the spreadsheet",
                    },
                    "chart_id": {"type": "integer", "description": "The ID of the chart to delete"},
                },
                "required": ["spreadsheet_id", "chart_id"],
            },
        ),
        Tool(
            name="list_charts",
            description="List all charts in a spreadsheet",
            inputSchema={
                "type": "object",
                "properties": {
                    "spreadsheet_id": {
                        "type": "string",
                        "description": "The ID of the spreadsheet",
                    },
                    "sheet_id": {
                        "type": "integer",
                        "description": "The ID of the sheet (optional, lists charts from all sheets if not provided)",
                    },
                },
                "required": ["spreadsheet_id"],
            },
        ),
        Tool(
            name="create_table",
            description="Create a native Google Sheets table with defined range, columns, and formatting",
            inputSchema={
                "type": "object",
                "properties": {
                    "spreadsheet_id": {"type": "string", "description": "The ID of the spreadsheet"},
                    "sheet_id": {"type": "integer", "description": "The ID of the sheet"},
                    "range": {
                        "type": "object",
                        "properties": {
                            "start_row": {"type": "integer", "description": "Starting row index (0-based)"},
                            "end_row": {"type": "integer", "description": "Ending row index (exclusive)"},
                            "start_column": {"type": "integer", "description": "Starting column index (0-based)"},
                            "end_column": {"type": "integer", "description": "Ending column index (exclusive)"},
                        },
                        "required": ["start_row", "end_row", "start_column", "end_column"],
                        "description": "The range to convert to a table",
                    },
                    "table_id": {
                        "type": "string",
                        "description": "Unique identifier for the table (optional, will be auto-generated if not provided)",
                    },
                    "columns": {
                        "type": "array",
                        "items": {
                            "type": "object",
                            "properties": {
                                "data_column_index": {
                                    "type": "integer",
                                    "description": "0-based index of the column in the table range",
                                },
                                "data_source_type": {
                                    "type": "string",
                                    "enum": ["NORMAL", "CALCULATED"],
                                    "description": "Type of data source for the column",
                                },
                            },
                        },
                        "description": "Column configurations (optional)",
                    },
                },
                "required": ["spreadsheet_id", "sheet_id", "range"],
            },
        ),
        Tool(
            name="get_table",
            description="Retrieve information about a specific table",
            inputSchema={
                "type": "object",
                "properties": {
                    "spreadsheet_id": {"type": "string", "description": "The ID of the spreadsheet"},
                    "table_id": {"type": "string", "description": "The ID of the table"},
                },
                "required": ["spreadsheet_id", "table_id"],
            },
        ),
        Tool(
            name="update_table",
            description="Update properties of an existing table",
            inputSchema={
                "type": "object",
                "properties": {
                    "spreadsheet_id": {"type": "string", "description": "The ID of the spreadsheet"},
                    "table_id": {"type": "string", "description": "The ID of the table"},
                    "range": {
                        "type": "object",
                        "properties": {
                            "start_row": {"type": "integer"},
                            "end_row": {"type": "integer"},
                            "start_column": {"type": "integer"},
                            "end_column": {"type": "integer"},
                        },
                        "description": "New range for the table (optional)",
                    },
                    "columns": {
                        "type": "array",
                        "items": {
                            "type": "object",
                            "properties": {
                                "data_column_index": {"type": "integer"},
                                "data_source_type": {
                                    "type": "string",
                                    "enum": ["NORMAL", "CALCULATED"],
                                },
                            },
                        },
                        "description": "Updated column configurations (optional)",
                    },
                    "update_mask": {
                        "type": "string",
                        "description": "Fields to update (e.g., 'range,columns')",
                    },
                },
                "required": ["spreadsheet_id", "table_id"],
            },
        ),
        Tool(
            name="delete_table",
            description="Delete a table from the spreadsheet",
            inputSchema={
                "type": "object",
                "properties": {
                    "spreadsheet_id": {"type": "string", "description": "The ID of the spreadsheet"},
                    "table_id": {"type": "string", "description": "The ID of the table to delete"},
                },
                "required": ["spreadsheet_id", "table_id"],
            },
        ),
        Tool(
            name="list_tables",
            description="List all tables in a spreadsheet",
            inputSchema={
                "type": "object",
                "properties": {
                    "spreadsheet_id": {"type": "string", "description": "The ID of the spreadsheet"},
                },
                "required": ["spreadsheet_id"],
            },
        ),
    ]
async def execute_tool(service, name: str, arguments: dict[str, Any]) -> dict[str, Any]:
    """Execute the requested tool operation."""

    if name == "create_spreadsheet":
        spreadsheet_body = {"properties": {"title": arguments["title"]}}
        if "sheets" in arguments:
            spreadsheet_body["sheets"] = [
                {"properties": {"title": sheet_name}} for sheet_name in arguments["sheets"]
            ]

        result = service.spreadsheets().create(body=spreadsheet_body).execute()
        return {
            "spreadsheet_id": result["spreadsheetId"],
            "spreadsheet_url": result["spreadsheetUrl"],
            "title": result["properties"]["title"],
            "sheets": [s["properties"]["title"] for s in result.get("sheets", [])],
        }

    elif name == "get_spreadsheet":
        result = service.spreadsheets().get(spreadsheetId=arguments["spreadsheet_id"]).execute()
        return {
            "spreadsheet_id": result["spreadsheetId"],
            "title": result["properties"]["title"],
            "sheets": [
                {
                    "sheet_id": s["properties"]["sheetId"],
                    "title": s["properties"]["title"],
                    "row_count": s["properties"]["gridProperties"]["rowCount"],
                    "column_count": s["properties"]["gridProperties"]["columnCount"],
                }
                for s in result.get("sheets", [])
            ],
        }

    elif name == "read_range":
        result = (
            service.spreadsheets()
            .values()
            .get(spreadsheetId=arguments["spreadsheet_id"], range=arguments["range"])
            .execute()
        )
        return {"range": result.get("range"), "values": result.get("values", [])}

    elif name == "write_range":
        body = {"values": arguments["values"]}
        result = (
            service.spreadsheets()
            .values()
            .update(
                spreadsheetId=arguments["spreadsheet_id"],
                range=arguments["range"],
                valueInputOption="USER_ENTERED",
                body=body,
            )
            .execute()
        )
        return {
            "updated_range": result.get("updatedRange"),
            "updated_rows": result.get("updatedRows"),
            "updated_columns": result.get("updatedColumns"),
            "updated_cells": result.get("updatedCells"),
        }

    elif name == "append_rows":
        body = {"values": arguments["values"]}
        result = (
            service.spreadsheets()
            .values()
            .append(
                spreadsheetId=arguments["spreadsheet_id"],
                range=arguments["range"],
                valueInputOption="USER_ENTERED",
                insertDataOption="INSERT_ROWS",
                body=body,
            )
            .execute()
        )
        return {
            "updated_range": result.get("updates", {}).get("updatedRange"),
            "updated_rows": result.get("updates", {}).get("updatedRows"),
            "updated_cells": result.get("updates", {}).get("updatedCells"),
        }

    elif name == "clear_range":
        result = (
            service.spreadsheets()
            .values()
            .clear(spreadsheetId=arguments["spreadsheet_id"], range=arguments["range"])
            .execute()
        )
        return {"cleared_range": result.get("clearedRange")}

    elif name == "add_sheet":
        requests = [{"addSheet": {"properties": {"title": arguments["title"]}}}]
        result = (
            service.spreadsheets()
            .batchUpdate(spreadsheetId=arguments["spreadsheet_id"], body={"requests": requests})
            .execute()
        )
        reply = result.get("replies", [{}])[0].get("addSheet", {})
        return {
            "sheet_id": reply.get("properties", {}).get("sheetId"),
            "title": reply.get("properties", {}).get("title"),
        }

    elif name == "delete_sheet":
        requests = [{"deleteSheet": {"sheetId": arguments["sheet_id"]}}]
        service.spreadsheets().batchUpdate(
            spreadsheetId=arguments["spreadsheet_id"], body={"requests": requests}
        ).execute()
        return {"deleted": True, "sheet_id": arguments["sheet_id"]}

    elif name == "format_cells":
        cell_format = {}
        if arguments.get("bold") or arguments.get("italic"):
            cell_format["textFormat"] = {
                "bold": arguments.get("bold", False),
                "italic": arguments.get("italic", False),
            }
        if arguments.get("background_color"):
            cell_format["backgroundColor"] = arguments["background_color"]

        requests = [
            {
                "repeatCell": {
                    "range": {
                        "sheetId": arguments["sheet_id"],
                        "startRowIndex": arguments["start_row"],
                        "endRowIndex": arguments["end_row"],
                        "startColumnIndex": arguments["start_column"],
                        "endColumnIndex": arguments["end_column"],
                    },
                    "cell": {"userEnteredFormat": cell_format},
                    "fields": "userEnteredFormat",
                }
            }
        ]

        service.spreadsheets().batchUpdate(
            spreadsheetId=arguments["spreadsheet_id"], body={"requests": requests}
        ).execute()
        return {"formatted": True}

    elif name == "batch_update":
        data = [{"range": item["range"], "values": item["values"]} for item in arguments["data"]]
        body = {"valueInputOption": "USER_ENTERED", "data": data}
        result = (
            service.spreadsheets()
            .values()
            .batchUpdate(spreadsheetId=arguments["spreadsheet_id"], body=body)
            .execute()
        )
        return {
            "total_updated_cells": result.get("totalUpdatedCells"),
            "total_updated_rows": result.get("totalUpdatedRows"),
            "total_updated_columns": result.get("totalUpdatedColumns"),
            "total_updated_sheets": result.get("totalUpdatedSheets"),
        }

    elif name == "read_formulas":
        result = (
            service.spreadsheets()
            .get(
                spreadsheetId=arguments["spreadsheet_id"],
                ranges=[arguments["range"]],
                fields="sheets/data/rowData/values/userEnteredValue,sheets/data/rowData/values/formattedValue",
            )
            .execute()
        )

        formulas = []
        if "sheets" in result and result["sheets"]:
            sheet_data = result["sheets"][0].get("data", [])
            if sheet_data:
                for row_data in sheet_data[0].get("rowData", []):
                    row_formulas = []
                    for cell in row_data.get("values", []):
                        user_entered = cell.get("userEnteredValue", {})
                        if "formulaValue" in user_entered:
                            row_formulas.append(user_entered["formulaValue"])
                        else:
                            row_formulas.append(cell.get("formattedValue", ""))
                    formulas.append(row_formulas)

        return {"range": arguments["range"], "formulas": formulas}

    elif name == "write_formulas":
        body = {"values": arguments["formulas"]}
        result = (
            service.spreadsheets()
            .values()
            .update(
                spreadsheetId=arguments["spreadsheet_id"],
                range=arguments["range"],
                valueInputOption="USER_ENTERED",  # This allows formulas to be entered
                body=body,
            )
            .execute()
        )
        return {
            "updated_range": result.get("updatedRange"),
            "updated_rows": result.get("updatedRows"),
            "updated_cells": result.get("updatedCells"),
        }

    elif name == "create_named_range":
        requests = [
            {
                "addNamedRange": {
                    "namedRange": {
                        "name": arguments["name"],
                        "range": {
                            "sheetId": arguments["sheet_id"],
                            "startRowIndex": arguments["start_row"],
                            "endRowIndex": arguments["end_row"],
                            "startColumnIndex": arguments["start_column"],
                            "endColumnIndex": arguments["end_column"],
                        },
                    }
                }
            }
        ]
        result = (
            service.spreadsheets()
            .batchUpdate(spreadsheetId=arguments["spreadsheet_id"], body={"requests": requests})
            .execute()
        )
        reply = result.get("replies", [{}])[0].get("addNamedRange", {})
        return {
            "named_range_id": reply.get("namedRange", {}).get("namedRangeId"),
            "name": arguments["name"],
        }

    elif name == "list_named_ranges":
        result = (
            service.spreadsheets()
            .get(spreadsheetId=arguments["spreadsheet_id"], fields="namedRanges")
            .execute()
        )
        named_ranges = result.get("namedRanges", [])
        return {
            "named_ranges": [
                {"id": nr.get("namedRangeId"), "name": nr.get("name"), "range": nr.get("range")}
                for nr in named_ranges
            ]
        }

    elif name == "delete_named_range":
        requests = [{"deleteNamedRange": {"namedRangeId": arguments["named_range_id"]}}]
        service.spreadsheets().batchUpdate(
            spreadsheetId=arguments["spreadsheet_id"], body={"requests": requests}
        ).execute()
        return {"deleted": True, "named_range_id": arguments["named_range_id"]}

    elif name == "format_cells_advanced":
        cell_format = {}

        # Text alignment
        if arguments.get("horizontal_alignment") or arguments.get("vertical_alignment"):
            cell_format["horizontalAlignment"] = arguments.get("horizontal_alignment")
            cell_format["verticalAlignment"] = arguments.get("vertical_alignment")

        # Font
        text_format = {}
        if arguments.get("font_size"):
            text_format["fontSize"] = arguments["font_size"]
        if arguments.get("font_family"):
            text_format["fontFamily"] = arguments["font_family"]
        if arguments.get("text_color"):
            text_format["foregroundColor"] = arguments["text_color"]
        if text_format:
            cell_format["textFormat"] = text_format

        # Number format
        if arguments.get("number_format"):
            cell_format["numberFormat"] = {"type": "NUMBER", "pattern": arguments["number_format"]}

        # Wrap strategy
        if arguments.get("wrap_strategy"):
            cell_format["wrapStrategy"] = arguments["wrap_strategy"]

        # Borders
        borders = {}
        for side in ["top", "bottom", "left", "right"]:
            border_key = f"border_{side}"
            if arguments.get(border_key):
                border_spec = arguments[border_key]
                borders[side] = {
                    "style": border_spec.get("style", "SOLID"),
                    "color": border_spec.get("color", {"red": 0, "green": 0, "blue": 0}),
                }
        if borders:
            cell_format.update(borders)

        requests = [
            {
                "repeatCell": {
                    "range": {
                        "sheetId": arguments["sheet_id"],
                        "startRowIndex": arguments["start_row"],
                        "endRowIndex": arguments["end_row"],
                        "startColumnIndex": arguments["start_column"],
                        "endColumnIndex": arguments["end_column"],
                    },
                    "cell": {"userEnteredFormat": cell_format},
                    "fields": "userEnteredFormat",
                }
            }
        ]

        service.spreadsheets().batchUpdate(
            spreadsheetId=arguments["spreadsheet_id"], body={"requests": requests}
        ).execute()
        return {"formatted": True}

    elif name == "set_data_validation":
        validation_rule = {
            "condition": {},
            "showCustomUi": arguments.get("show_dropdown", True),
            "strict": arguments.get("strict", True),
        }

        val_type = arguments["validation_type"]

        if val_type == "ONE_OF_LIST":
            validation_rule["condition"] = {
                "type": "ONE_OF_LIST",
                "values": [{"userEnteredValue": v} for v in arguments.get("values", [])],
            }
        elif val_type == "ONE_OF_RANGE":
            validation_rule["condition"] = {
                "type": "ONE_OF_RANGE",
                "values": [{"userEnteredValue": arguments.get("range_reference", "")}],
            }
        elif val_type == "NUMBER_GREATER":
            validation_rule["condition"] = {
                "type": "NUMBER_GREATER",
                "values": [{"userEnteredValue": arguments.get("min_value", "0")}],
            }
        elif val_type == "NUMBER_LESS":
            validation_rule["condition"] = {
                "type": "NUMBER_LESS",
                "values": [{"userEnteredValue": arguments.get("max_value", "100")}],
            }
        elif val_type == "NUMBER_BETWEEN":
            validation_rule["condition"] = {
                "type": "NUMBER_BETWEEN",
                "values": [
                    {"userEnteredValue": arguments.get("min_value", "0")},
                    {"userEnteredValue": arguments.get("max_value", "100")},
                ],
            }
        elif val_type == "TEXT_CONTAINS":
            validation_rule["condition"] = {
                "type": "TEXT_CONTAINS",
                "values": [{"userEnteredValue": arguments.get("text_value", "")}],
            }
        elif val_type == "DATE_BETWEEN":
            validation_rule["condition"] = {
                "type": "DATE_BETWEEN",
                "values": [
                    {"userEnteredValue": arguments.get("min_value", "")},
                    {"userEnteredValue": arguments.get("max_value", "")},
                ],
            }

        requests = [
            {
                "setDataValidation": {
                    "range": {
                        "sheetId": arguments["sheet_id"],
                        "startRowIndex": arguments["start_row"],
                        "endRowIndex": arguments["end_row"],
                        "startColumnIndex": arguments["start_column"],
                        "endColumnIndex": arguments["end_column"],
                    },
                    "rule": validation_rule,
                }
            }
        ]

        service.spreadsheets().batchUpdate(
            spreadsheetId=arguments["spreadsheet_id"], body={"requests": requests}
        ).execute()
        return {"validation_set": True}

    elif name == "insert_dimension":
        requests = [
            {
                "insertDimension": {
                    "range": {
                        "sheetId": arguments["sheet_id"],
                        "dimension": arguments["dimension"],
                        "startIndex": arguments["start_index"],
                        "endIndex": arguments["end_index"],
                    }
                }
            }
        ]
        service.spreadsheets().batchUpdate(
            spreadsheetId=arguments["spreadsheet_id"], body={"requests": requests}
        ).execute()
        count = arguments["end_index"] - arguments["start_index"]
        return {"inserted": True, "dimension": arguments["dimension"], "count": count}

    elif name == "delete_dimension":
        requests = [
            {
                "deleteDimension": {
                    "range": {
                        "sheetId": arguments["sheet_id"],
                        "dimension": arguments["dimension"],
                        "startIndex": arguments["start_index"],
                        "endIndex": arguments["end_index"],
                    }
                }
            }
        ]
        service.spreadsheets().batchUpdate(
            spreadsheetId=arguments["spreadsheet_id"], body={"requests": requests}
        ).execute()
        count = arguments["end_index"] - arguments["start_index"]
        return {"deleted": True, "dimension": arguments["dimension"], "count": count}

    elif name == "auto_resize_dimensions":
        requests = [
            {
                "autoResizeDimensions": {
                    "dimensions": {
                        "sheetId": arguments["sheet_id"],
                        "dimension": arguments["dimension"],
                        "startIndex": arguments["start_index"],
                        "endIndex": arguments["end_index"],
                    }
                }
            }
        ]
        service.spreadsheets().batchUpdate(
            spreadsheetId=arguments["spreadsheet_id"], body={"requests": requests}
        ).execute()
        return {"resized": True}

    elif name == "find_replace":
        find_replace_request = {
            "find": arguments["find"],
            "replacement": arguments["replace"],
            "matchCase": arguments.get("match_case", False),
            "matchEntireCell": arguments.get("match_entire_cell", False),
            "searchByRegex": False,
            "includeFormulas": arguments.get("search_formulas", False),
        }

        if "sheet_id" in arguments:
            find_replace_request["sheetId"] = arguments["sheet_id"]

        requests = [{"findReplace": find_replace_request}]

        result = (
            service.spreadsheets()
            .batchUpdate(spreadsheetId=arguments["spreadsheet_id"], body={"requests": requests})
            .execute()
        )

        occurrences_changed = (
            result.get("replies", [{}])[0].get("findReplace", {}).get("occurrencesChanged", 0)
        )
        return {
            "occurrences_changed": occurrences_changed,
            "find": arguments["find"],
            "replace": arguments["replace"],
        }

    elif name == "duplicate_sheet":
        requests = [
            {
                "duplicateSheet": {
                    "sourceSheetId": arguments["source_sheet_id"],
                    "newSheetName": arguments.get("new_sheet_name"),
                }
            }
        ]
        result = (
            service.spreadsheets()
            .batchUpdate(spreadsheetId=arguments["spreadsheet_id"], body={"requests": requests})
            .execute()
        )

        reply = result.get("replies", [{}])[0].get("duplicateSheet", {})
        sheet_props = reply.get("properties", {})
        return {"sheet_id": sheet_props.get("sheetId"), "title": sheet_props.get("title")}

    elif name == "sort_range":
        sort_specs = []
        for spec in arguments.get("sort_specs", []):
            sort_specs.append(
                {
                    "dimensionIndex": spec["dimension_index"],
                    "sortOrder": "ASCENDING" if spec.get("ascending", True) else "DESCENDING",
                }
            )

        requests = [
            {
                "sortRange": {
                    "range": {
                        "sheetId": arguments["sheet_id"],
                        "startRowIndex": arguments["start_row"],
                        "endRowIndex": arguments["end_row"],
                        "startColumnIndex": arguments["start_column"],
                        "endColumnIndex": arguments["end_column"],
                    },
                    "sortSpecs": sort_specs,
                }
            }
        ]

        service.spreadsheets().batchUpdate(
            spreadsheetId=arguments["spreadsheet_id"], body={"requests": requests}
        ).execute()
        return {"sorted": True}

    elif name == "merge_cells":
        requests = [
            {
                "mergeCells": {
                    "range": {
                        "sheetId": arguments["sheet_id"],
                        "startRowIndex": arguments["start_row"],
                        "endRowIndex": arguments["end_row"],
                        "startColumnIndex": arguments["start_column"],
                        "endColumnIndex": arguments["end_column"],
                    },
                    "mergeType": arguments["merge_type"],
                }
            }
        ]
        service.spreadsheets().batchUpdate(
            spreadsheetId=arguments["spreadsheet_id"], body={"requests": requests}
        ).execute()
        return {"merged": True}

    elif name == "unmerge_cells":
        requests = [
            {
                "unmergeCells": {
                    "range": {
                        "sheetId": arguments["sheet_id"],
                        "startRowIndex": arguments["start_row"],
                        "endRowIndex": arguments["end_row"],
                        "startColumnIndex": arguments["start_column"],
                        "endColumnIndex": arguments["end_column"],
                    }
                }
            }
        ]
        service.spreadsheets().batchUpdate(
            spreadsheetId=arguments["spreadsheet_id"], body={"requests": requests}
        ).execute()
        return {"unmerged": True}

    elif name == "create_chart":
        # Build the chart spec
        chart_spec = {
            "title": arguments.get("title", ""),
            "basicChart": {
                "chartType": arguments["chart_type"],
                "legendPosition": arguments.get("legend_position", "RIGHT_LEGEND"),
                "domains": [
                    {
                        "domain": {
                            "sourceRange": {
                                "sources": [
                                    {
                                        "sheetId": arguments["data_range"]["sheet_id"],
                                        "startRowIndex": arguments["data_range"]["start_row"],
                                        "endRowIndex": arguments["data_range"]["end_row"],
                                        "startColumnIndex": arguments["data_range"]["start_column"],
                                        "endColumnIndex": arguments["data_range"]["start_column"] + 1,
                                    }
                                ]
                            }
                        }
                    }
                ],
                "series": [
                    {
                        "series": {
                            "sourceRange": {
                                "sources": [
                                    {
                                        "sheetId": arguments["data_range"]["sheet_id"],
                                        "startRowIndex": arguments["data_range"]["start_row"],
                                        "endRowIndex": arguments["data_range"]["end_row"],
                                        "startColumnIndex": arguments["data_range"]["start_column"] + 1,
                                        "endColumnIndex": arguments["data_range"]["end_column"],
                                    }
                                ]
                            }
                        }
                    }
                ],
            },
        }

        # Build the position
        position = arguments.get("position")
        if position and "overlay_position" in position:
            overlay_pos = position["overlay_position"]
            if "anchor_cell" in overlay_pos:
                anchor = overlay_pos["anchor_cell"]
                chart_position = {
                    "overlayPosition": {
                        "anchorCell": {
                            "sheetId": anchor.get("sheet_id", arguments["sheet_id"]),
                            "rowIndex": anchor.get("row_index", 0),
                            "columnIndex": anchor.get("column_index", 0),
                        }
                    }
                }
            else:
                chart_position = None
        else:
            chart_position = None

        # Build the request
        add_chart_request = {"spec": chart_spec}
        if chart_position:
            add_chart_request["position"] = chart_position

        requests = [{"addChart": add_chart_request}]

        result = (
            service.spreadsheets()
            .batchUpdate(spreadsheetId=arguments["spreadsheet_id"], body={"requests": requests})
            .execute()
        )

        # Extract chart ID from response
        reply = result.get("replies", [{}])[0].get("addChart", {})
        chart = reply.get("chart", {})
        return {
            "chart_id": chart.get("chartId"),
            "title": arguments.get("title", ""),
            "chart_type": arguments["chart_type"],
        }

    elif name == "update_chart":
        # First, get the current chart to build upon it
        spreadsheet = (
            service.spreadsheets()
            .get(spreadsheetId=arguments["spreadsheet_id"], fields="sheets/charts")
            .execute()
        )

        # Find the chart
        target_chart = None
        for sheet in spreadsheet.get("sheets", []):
            for chart in sheet.get("charts", []):
                if chart.get("chartId") == arguments["chart_id"]:
                    target_chart = chart
                    break
            if target_chart:
                break

        if not target_chart:
            raise ValueError(f"Chart with ID {arguments['chart_id']} not found")

        # Build update spec based on provided arguments
        chart_spec = target_chart.get("spec", {})

        # Update title if provided
        if "title" in arguments:
            chart_spec["title"] = arguments["title"]

        # Update chart type if provided
        if "chart_type" in arguments:
            if "basicChart" not in chart_spec:
                chart_spec["basicChart"] = {}
            chart_spec["basicChart"]["chartType"] = arguments["chart_type"]

        # Update legend position if provided
        if "legend_position" in arguments:
            if "basicChart" not in chart_spec:
                chart_spec["basicChart"] = {}
            chart_spec["basicChart"]["legendPosition"] = arguments["legend_position"]

        # Update data range if provided
        if "data_range" in arguments:
            data_range = arguments["data_range"]
            if "basicChart" not in chart_spec:
                chart_spec["basicChart"] = {}

            chart_spec["basicChart"]["domains"] = [
                {
                    "domain": {
                        "sourceRange": {
                            "sources": [
                                {
                                    "sheetId": data_range["sheet_id"],
                                    "startRowIndex": data_range["start_row"],
                                    "endRowIndex": data_range["end_row"],
                                    "startColumnIndex": data_range["start_column"],
                                    "endColumnIndex": data_range["start_column"] + 1,
                                }
                            ]
                        }
                    }
                }
            ]
            chart_spec["basicChart"]["series"] = [
                {
                    "series": {
                        "sourceRange": {
                            "sources": [
                                {
                                    "sheetId": data_range["sheet_id"],
                                    "startRowIndex": data_range["start_row"],
                                    "endRowIndex": data_range["end_row"],
                                    "startColumnIndex": data_range["start_column"] + 1,
                                    "endColumnIndex": data_range["end_column"],
                                }
                            ]
                        }
                    }
                }
            ]

        requests = [{"updateChartSpec": {"chartId": arguments["chart_id"], "spec": chart_spec}}]

        service.spreadsheets().batchUpdate(
            spreadsheetId=arguments["spreadsheet_id"], body={"requests": requests}
        ).execute()

        return {"updated": True, "chart_id": arguments["chart_id"]}

    elif name == "delete_chart":
        requests = [{"deleteEmbeddedObject": {"objectId": arguments["chart_id"]}}]

        service.spreadsheets().batchUpdate(
            spreadsheetId=arguments["spreadsheet_id"], body={"requests": requests}
        ).execute()

        return {"deleted": True, "chart_id": arguments["chart_id"]}

    elif name == "list_charts":
        # Get spreadsheet with charts
        fields = "sheets(properties(sheetId,title),charts(chartId,position,spec))"
        result = (
            service.spreadsheets()
            .get(spreadsheetId=arguments["spreadsheet_id"], fields=fields)
            .execute()
        )

        charts = []
        for sheet in result.get("sheets", []):
            sheet_id = sheet.get("properties", {}).get("sheetId")
            sheet_title = sheet.get("properties", {}).get("title")

            # Filter by sheet_id if provided
            if "sheet_id" in arguments and sheet_id != arguments["sheet_id"]:
                continue

            for chart in sheet.get("charts", []):
                chart_info = {
                    "chart_id": chart.get("chartId"),
                    "sheet_id": sheet_id,
                    "sheet_title": sheet_title,
                    "title": chart.get("spec", {}).get("title", ""),
                }

                # Add chart type if available
                spec = chart.get("spec", {})
                if "basicChart" in spec:
                    chart_info["chart_type"] = spec["basicChart"].get("chartType", "")
                    chart_info["legend_position"] = spec["basicChart"].get("legendPosition", "")

                charts.append(chart_info)

        return {"charts": charts, "total": len(charts)}

    elif name == "create_table":
        # Build table range
        table_range = {
            "sheetId": arguments["sheet_id"],
            "startRowIndex": arguments["range"]["start_row"],
            "endRowIndex": arguments["range"]["end_row"],
            "startColumnIndex": arguments["range"]["start_column"],
            "endColumnIndex": arguments["range"]["end_column"],
        }

        # Build table columns if provided
        columns = []
        if "columns" in arguments:
            for col in arguments["columns"]:
                column = {"dataColumnIndex": col["data_column_index"]}
                if "data_source_type" in col:
                    column["dataSourceColumnReference"] = {"name": col["data_source_type"]}
                columns.append(column)

        # Build create table request
        create_table_request = {
            "addTable": {
                "table": {
                    "range": table_range,
                }
            }
        }

        # Add table ID if provided
        if "table_id" in arguments:
            create_table_request["addTable"]["table"]["tableId"] = arguments["table_id"]

        # Add columns if provided
        if columns:
            create_table_request["addTable"]["table"]["columns"] = columns

        # Execute request
        result = (
            service.spreadsheets()
            .batchUpdate(
                spreadsheetId=arguments["spreadsheet_id"],
                body={"requests": [create_table_request]},
            )
            .execute()
        )

        # Extract table ID from response
        reply = result.get("replies", [{}])[0].get("addTable", {})
        table = reply.get("table", {})

        return {
            "created": True,
            "table_id": table.get("tableId"),
            "range": arguments["range"],
        }

    elif name == "get_table":
        # Get spreadsheet with tables
        result = (
            service.spreadsheets()
            .get(
                spreadsheetId=arguments["spreadsheet_id"],
                fields="sheets(data(tableRanges))",
                includeGridData=True,
            )
            .execute()
        )

        # Find the specified table
        target_table = None
        for sheet in result.get("sheets", []):
            for data in sheet.get("data", []):
                for table in data.get("tableRanges", []):
                    if table.get("tableId") == arguments["table_id"]:
                        target_table = table
                        break
                if target_table:
                    break
            if target_table:
                break

        if not target_table:
            raise ValueError(f"Table with ID {arguments['table_id']} not found")

        # Extract table information
        table_range = target_table.get("range", {})
        return {
            "table_id": target_table.get("tableId"),
            "range": {
                "sheet_id": table_range.get("sheetId"),
                "start_row": table_range.get("startRowIndex"),
                "end_row": table_range.get("endRowIndex"),
                "start_column": table_range.get("startColumnIndex"),
                "end_column": table_range.get("endColumnIndex"),
            },
            "columns": target_table.get("columns", []),
        }

    elif name == "update_table":
        # Build update table request
        update_fields = []
        table_updates = {"tableId": arguments["table_id"]}

        # Update range if provided
        if "range" in arguments:
            table_updates["range"] = {
                "startRowIndex": arguments["range"]["start_row"],
                "endRowIndex": arguments["range"]["end_row"],
                "startColumnIndex": arguments["range"]["start_column"],
                "endColumnIndex": arguments["range"]["end_column"],
            }
            update_fields.append("range")

        # Update columns if provided
        if "columns" in arguments:
            columns = []
            for col in arguments["columns"]:
                column = {"dataColumnIndex": col["data_column_index"]}
                if "data_source_type" in col:
                    column["dataSourceColumnReference"] = {"name": col["data_source_type"]}
                columns.append(column)
            table_updates["columns"] = columns
            update_fields.append("columns")

        # Build field mask
        field_mask = arguments.get("update_mask", ",".join(update_fields))

        update_table_request = {
            "updateTable": {
                "table": table_updates,
                "fields": field_mask,
            }
        }

        # Execute request
        result = (
            service.spreadsheets()
            .batchUpdate(
                spreadsheetId=arguments["spreadsheet_id"],
                body={"requests": [update_table_request]},
            )
            .execute()
        )

        return {
            "updated": True,
            "table_id": arguments["table_id"],
            "fields": field_mask,
        }

    elif name == "delete_table":
        # Build delete table request
        delete_table_request = {"deleteTable": {"tableId": arguments["table_id"]}}

        # Execute request
        service.spreadsheets().batchUpdate(
            spreadsheetId=arguments["spreadsheet_id"],
            body={"requests": [delete_table_request]},
        ).execute()

        return {"deleted": True, "table_id": arguments["table_id"]}

    elif name == "list_tables":
        # Get spreadsheet with tables
        result = (
            service.spreadsheets()
            .get(
                spreadsheetId=arguments["spreadsheet_id"],
                fields="sheets(properties(sheetId,title),data(tableRanges))",
                includeGridData=True,
            )
            .execute()
        )

        tables = []
        for sheet in result.get("sheets", []):
            sheet_id = sheet.get("properties", {}).get("sheetId")
            sheet_title = sheet.get("properties", {}).get("title")

            for data in sheet.get("data", []):
                for table in data.get("tableRanges", []):
                    table_range = table.get("range", {})
                    table_info = {
                        "table_id": table.get("tableId"),
                        "sheet_id": sheet_id,
                        "sheet_title": sheet_title,
                        "range": {
                            "start_row": table_range.get("startRowIndex"),
                            "end_row": table_range.get("endRowIndex"),
                            "start_column": table_range.get("startColumnIndex"),
                            "end_column": table_range.get("endColumnIndex"),
                        },
                        "column_count": len(table.get("columns", [])),
                    }
                    tables.append(table_info)

        return {"tables": tables, "total": len(tables)}

    else:
        raise ValueError(f"Unknown tool: {name}")
