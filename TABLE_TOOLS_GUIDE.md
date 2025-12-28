# Google Sheets MCP Server - Native Tables API Guide

This guide covers the native Google Sheets Tables API tools available in the Google Sheets MCP server.

## Overview

The native Tables API provides first-class support for Google Sheets tables, which were introduced in April 2025. These are similar to Microsoft Excel's smart tables and provide a structured way to manage tabular data with automatic formatting, filtering, and column management.

**Official Documentation:** https://developers.google.com/sheets/api/guides/tables

Unlike the older approach of combining filters and banding, native tables are actual API resources with unique table IDs, automatic styling, and built-in data management features.

## Available Tools

### 1. create_table

Creates a native Google Sheets table from a specified range.

**Parameters:**
- `spreadsheet_id` (required): The ID of the spreadsheet
- `sheet_id` (required): The ID of the sheet containing the range
- `range` (required): Object specifying the table range
  - `start_row`: Starting row index (0-based)
  - `end_row`: Ending row index (exclusive)
  - `start_column`: Starting column index (0-based)
  - `end_column`: Ending column index (exclusive)
- `table_id` (optional): Unique identifier for the table (auto-generated if not provided)
- `columns` (optional): Array of column configurations
  - `data_column_index`: 0-based index of the column in the table range
  - `data_source_type`: Type of data source ("NORMAL" or "CALCULATED")

**Returns:**
```json
{
  "created": true,
  "table_id": "TABLE_abc123",
  "range": {
    "start_row": 0,
    "end_row": 10,
    "start_column": 0,
    "end_column": 5
  }
}
```

**Example:**
```python
# Create a table from A1:E10 with auto-generated ID
result = await call_tool("create_table", {
    "spreadsheet_id": "your-spreadsheet-id",
    "sheet_id": 0,
    "range": {
        "start_row": 0,
        "end_row": 10,
        "start_column": 0,
        "end_column": 5
    }
})

# Create a table with custom ID
result = await call_tool("create_table", {
    "spreadsheet_id": "your-spreadsheet-id",
    "sheet_id": 0,
    "range": {
        "start_row": 0,
        "end_row": 10,
        "start_column": 0,
        "end_column": 5
    },
    "table_id": "sales_data_2024"
})

# Create a table with column configurations
result = await call_tool("create_table", {
    "spreadsheet_id": "your-spreadsheet-id",
    "sheet_id": 0,
    "range": {
        "start_row": 0,
        "end_row": 10,
        "start_column": 0,
        "end_column": 5
    },
    "columns": [
        {"data_column_index": 0, "data_source_type": "NORMAL"},
        {"data_column_index": 1, "data_source_type": "NORMAL"},
        {"data_column_index": 2, "data_source_type": "CALCULATED"}
    ]
})
```

### 2. get_table

Retrieves detailed information about a specific table.

**Parameters:**
- `spreadsheet_id` (required): The ID of the spreadsheet
- `table_id` (required): The ID of the table to retrieve

**Returns:**
```json
{
  "table_id": "TABLE_abc123",
  "range": {
    "sheet_id": 0,
    "start_row": 0,
    "end_row": 10,
    "start_column": 0,
    "end_column": 5
  },
  "columns": [
    {
      "dataColumnIndex": 0,
      "dataSourceColumnReference": {"name": "NORMAL"}
    },
    {
      "dataColumnIndex": 1,
      "dataSourceColumnReference": {"name": "NORMAL"}
    }
  ]
}
```

**Example:**
```python
# Get table details
result = await call_tool("get_table", {
    "spreadsheet_id": "your-spreadsheet-id",
    "table_id": "TABLE_abc123"
})
```

### 3. update_table

Updates properties of an existing table, such as its range or column configurations.

**Parameters:**
- `spreadsheet_id` (required): The ID of the spreadsheet
- `table_id` (required): The ID of the table to update
- `range` (optional): New range for the table
  - `start_row`: Starting row index (0-based)
  - `end_row`: Ending row index (exclusive)
  - `start_column`: Starting column index (0-based)
  - `end_column`: Ending column index (exclusive)
- `columns` (optional): Updated column configurations
  - `data_column_index`: 0-based index of the column
  - `data_source_type`: Type of data source ("NORMAL" or "CALCULATED")
- `update_mask` (optional): Comma-separated list of fields to update (e.g., "range,columns")
  - If not provided, automatically determined from provided parameters

**Returns:**
```json
{
  "updated": true,
  "table_id": "TABLE_abc123",
  "fields": "range,columns"
}
```

**Example:**
```python
# Expand table range
result = await call_tool("update_table", {
    "spreadsheet_id": "your-spreadsheet-id",
    "table_id": "TABLE_abc123",
    "range": {
        "start_row": 0,
        "end_row": 20,  # Extended from 10 to 20
        "start_column": 0,
        "end_column": 5
    }
})

# Update column configurations
result = await call_tool("update_table", {
    "spreadsheet_id": "your-spreadsheet-id",
    "table_id": "TABLE_abc123",
    "columns": [
        {"data_column_index": 0, "data_source_type": "NORMAL"},
        {"data_column_index": 1, "data_source_type": "CALCULATED"}
    ]
})

# Update with explicit field mask
result = await call_tool("update_table", {
    "spreadsheet_id": "your-spreadsheet-id",
    "table_id": "TABLE_abc123",
    "range": {
        "start_row": 0,
        "end_row": 15,
        "start_column": 0,
        "end_column": 6
    },
    "update_mask": "range"
})
```

### 4. delete_table

Deletes a table from the spreadsheet.

**Parameters:**
- `spreadsheet_id` (required): The ID of the spreadsheet
- `table_id` (required): The ID of the table to delete

**Returns:**
```json
{
  "deleted": true,
  "table_id": "TABLE_abc123"
}
```

**Example:**
```python
# Delete a table
result = await call_tool("delete_table", {
    "spreadsheet_id": "your-spreadsheet-id",
    "table_id": "TABLE_abc123"
})
```

### 5. list_tables

Lists all tables in a spreadsheet, optionally filtered by sheet.

**Parameters:**
- `spreadsheet_id` (required): The ID of the spreadsheet

**Returns:**
```json
{
  "tables": [
    {
      "table_id": "TABLE_abc123",
      "sheet_id": 0,
      "sheet_title": "Sheet1",
      "range": {
        "start_row": 0,
        "end_row": 10,
        "start_column": 0,
        "end_column": 5
      },
      "column_count": 5
    },
    {
      "table_id": "sales_2024",
      "sheet_id": 1,
      "sheet_title": "Sales",
      "range": {
        "start_row": 0,
        "end_row": 50,
        "start_column": 0,
        "end_column": 8
      },
      "column_count": 8
    }
  ],
  "total": 2
}
```

**Example:**
```python
# List all tables in spreadsheet
result = await call_tool("list_tables", {
    "spreadsheet_id": "your-spreadsheet-id"
})

# Iterate through tables
for table in result["tables"]:
    print(f"Table {table['table_id']} on {table['sheet_title']}")
    print(f"  Range: {table['range']}")
    print(f"  Columns: {table['column_count']}")
```

## Common Workflows

### Converting Existing Data to a Table

```python
# Convert data in cells A1:F100 on sheet ID 0 to a table
result = await call_tool("create_table", {
    "spreadsheet_id": "your-spreadsheet-id",
    "sheet_id": 0,
    "range": {
        "start_row": 0,      # Row 1 (0-based)
        "end_row": 100,      # Row 100 (exclusive, includes row 99)
        "start_column": 0,   # Column A (0-based)
        "end_column": 6      # Column F (exclusive, includes column E)
    }
})

print(f"Created table with ID: {result['table_id']}")
```

### Finding and Managing Tables

```python
# List all tables
tables = await call_tool("list_tables", {
    "spreadsheet_id": "your-spreadsheet-id"
})

# Get details for first table
if tables["total"] > 0:
    table_id = tables["tables"][0]["table_id"]

    # Get full table details
    details = await call_tool("get_table", {
        "spreadsheet_id": "your-spreadsheet-id",
        "table_id": table_id
    })

    # Expand the table by 10 rows
    current_end = details["range"]["end_row"]
    await call_tool("update_table", {
        "spreadsheet_id": "your-spreadsheet-id",
        "table_id": table_id,
        "range": {
            "start_row": details["range"]["start_row"],
            "end_row": current_end + 10,
            "start_column": details["range"]["start_column"],
            "end_column": details["range"]["end_column"]
        }
    })
```

### Working with Column Types

```python
# Create a table with mixed column types
result = await call_tool("create_table", {
    "spreadsheet_id": "your-spreadsheet-id",
    "sheet_id": 0,
    "range": {
        "start_row": 0,
        "end_row": 100,
        "start_column": 0,
        "end_column": 5
    },
    "table_id": "financial_data",
    "columns": [
        {"data_column_index": 0, "data_source_type": "NORMAL"},    # Date
        {"data_column_index": 1, "data_source_type": "NORMAL"},    # Description
        {"data_column_index": 2, "data_source_type": "NORMAL"},    # Amount
        {"data_column_index": 3, "data_source_type": "CALCULATED"}, # Tax
        {"data_column_index": 4, "data_source_type": "CALCULATED"}  # Total
    ]
})
```

## Important Notes

### Table IDs

- Table IDs are unique identifiers for tables within a spreadsheet
- If you don't provide a `table_id` during creation, Google Sheets auto-generates one (format: "TABLE_xxxxxxx")
- Custom table IDs must be unique within the spreadsheet
- Use descriptive IDs for easier management (e.g., "sales_2024", "inventory_main")

### Row and Column Indexing

All row and column indexes use **0-based indexing**:
- Row 1 in Sheets = index 0
- Row 2 in Sheets = index 1
- Column A in Sheets = index 0
- Column B in Sheets = index 1

The `end_row` and `end_column` parameters are **exclusive**, meaning they specify one position beyond the last included row/column.

**Example:**
```python
# To create a table covering A1:D10:
{
    "start_row": 0,     # Row 1
    "end_row": 10,      # Exclusive, so includes up to row 10
    "start_column": 0,  # Column A
    "end_column": 4     # Exclusive, so includes up to column D
}
```

### Column Configuration

- `data_column_index`: The 0-based position of the column within the table range (not the sheet)
  - For a table starting at column C, index 0 refers to column C
- `data_source_type`:
  - `"NORMAL"`: Regular data column
  - `"CALCULATED"`: Column with formulas or calculated values

### Table Features

Native tables automatically provide:
- **Structured references**: Use table names in formulas
- **Auto-expansion**: Tables can grow as you add data
- **Built-in filtering**: Filter views on table data
- **Consistent formatting**: Automatic styling and banding
- **Column headers**: First row treated as headers

## Troubleshooting

### "Table not found" error
- Verify the `table_id` is correct using `list_tables`
- Check that the table hasn't been deleted
- Ensure you're using the correct `spreadsheet_id`

### "Invalid range" error
- Verify row/column indexes are 0-based
- Ensure `end_row` > `start_row` and `end_column` > `start_column`
- Check that the range is within the sheet bounds
- Confirm the `sheet_id` is correct

### "Invalid column index" error
- Column indexes in the `columns` array must be relative to the table range
- For a table from columns C-F, use indexes 0-3 (not 2-5)
- Ensure all column indexes are within the table's column range

### Table not visible in Google Sheets
- Tables may take a few seconds to render in the UI
- Refresh the spreadsheet if changes don't appear
- Check that you have the correct permissions
- Ensure your Google Sheets version supports tables (feature released April 2025)

### Update not applied
- Verify you're using the correct `update_mask` or letting it auto-generate
- Check that the table ID exists
- Ensure the new range doesn't overlap with other tables
- Confirm you have edit permissions on the spreadsheet

## API Reference

### Request Types

The tools use these underlying Google Sheets API requests:

- **addTable**: Creates a new table (used by `create_table`)
- **updateTable**: Modifies table properties (used by `update_table`)
- **deleteTable**: Removes a table (used by `delete_table`)

### Retrieval Method

Tables are retrieved using:
```
spreadsheets().get(
    spreadsheetId=...,
    fields="sheets(data(tableRanges))",
    includeGridData=True
)
```

The `includeGridData=True` parameter is required to retrieve table information.

## Related Tools

For working with table data and formatting:
- `read_range` - Read data from table cells
- `write_range` - Write data to table cells
- `append_rows` - Add rows to the end of a table
- `format_cells` / `format_cells_advanced` - Format table cells
- `set_data_validation` - Add data validation to table columns
- `sort_range` - Sort table data

## Migration from Filter/Banding Approach

If you were previously using the composite filter+banding approach, here's how to migrate:

**Old approach (deprecated):**
```python
# Used setBasicFilter + addBanding
create_table(range, add_banding=True, freeze_header=True)
```

**New approach (native tables):**
```python
# Uses native addTable request
create_table(spreadsheet_id, sheet_id, range)
```

Key differences:
- Native tables have unique IDs you can reference
- Tables provide structured references for formulas
- Automatic styling and filtering built-in
- Better integration with Google Sheets features
- More reliable and performant

To migrate existing filter+banding ranges to native tables:
1. Note the range of your existing formatted data
2. Remove old formatting using existing tools if needed
3. Create a native table using `create_table` with the same range
4. The table will automatically apply appropriate styling
