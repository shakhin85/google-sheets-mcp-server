# Chart Tools Guide

This document describes the new chart functionality added to the Google Sheets MCP server.

## Overview

Four new tools have been added to enable comprehensive chart management:
- `create_chart` - Create new charts with customizable properties
- `update_chart` - Modify existing chart properties
- `delete_chart` - Remove charts from spreadsheets
- `list_charts` - Retrieve information about all charts

## Tool Details

### create_chart

Creates a new chart in a Google Sheet.

**Required Parameters:**
- `spreadsheet_id` (string) - The spreadsheet ID
- `sheet_id` (integer) - The sheet ID where the chart will be placed
- `chart_type` (string) - One of: LINE, AREA, BAR, COLUMN, PIE, SCATTER, COMBO
- `data_range` (object) - Range containing the data to chart
  - `sheet_id` (integer)
  - `start_row` (integer)
  - `end_row` (integer)
  - `start_column` (integer)
  - `end_column` (integer)

**Optional Parameters:**
- `title` (string) - Chart title
- `legend_position` (string) - One of: BOTTOM_LEGEND, LEFT_LEGEND, RIGHT_LEGEND, TOP_LEGEND, NO_LEGEND (default: RIGHT_LEGEND)
- `position` (object) - Chart placement on the sheet
  - `overlay_position.anchor_cell.sheet_id` (integer)
  - `overlay_position.anchor_cell.row_index` (integer)
  - `overlay_position.anchor_cell.column_index` (integer)

**Data Range Convention:**
- First column of the range is used as the domain (X-axis/categories)
- Remaining columns are used as series data (Y-axis/values)

**Example:**
```json
{
  "spreadsheet_id": "1oIpG1PBOo-I1FZnJN2mS5TnuSDg4ZeBU6F-bL6y49g8",
  "sheet_id": 0,
  "chart_type": "LINE",
  "title": "Monthly Sales Trends",
  "data_range": {
    "sheet_id": 0,
    "start_row": 0,
    "end_row": 13,
    "start_column": 0,
    "end_column": 2
  },
  "legend_position": "BOTTOM_LEGEND",
  "position": {
    "overlay_position": {
      "anchor_cell": {
        "sheet_id": 0,
        "row_index": 0,
        "column_index": 3
      }
    }
  }
}
```

**Returns:**
```json
{
  "chart_id": 123456789,
  "title": "Monthly Sales Trends",
  "chart_type": "LINE"
}
```

---

### update_chart

Updates properties of an existing chart. Only provided properties are updated; others remain unchanged.

**Required Parameters:**
- `spreadsheet_id` (string) - The spreadsheet ID
- `chart_id` (integer) - The ID of the chart to update

**Optional Parameters:**
- `title` (string) - New chart title
- `chart_type` (string) - New chart type (LINE, AREA, BAR, COLUMN, PIE, SCATTER, COMBO)
- `data_range` (object) - New data range (same structure as create_chart)
- `legend_position` (string) - New legend position

**Example:**
```json
{
  "spreadsheet_id": "1oIpG1PBOo-I1FZnJN2mS5TnuSDg4ZeBU6F-bL6y49g8",
  "chart_id": 123456789,
  "title": "Updated Sales Trends",
  "chart_type": "COLUMN"
}
```

**Returns:**
```json
{
  "success": true,
  "chart_id": 123456789
}
```

---

### delete_chart

Deletes a chart from a spreadsheet.

**Required Parameters:**
- `spreadsheet_id` (string) - The spreadsheet ID
- `chart_id` (integer) - The ID of the chart to delete

**Example:**
```json
{
  "spreadsheet_id": "1oIpG1PBOo-I1FZnJN2mS5TnuSDg4ZeBU6F-bL6y49g8",
  "chart_id": 123456789
}
```

**Returns:**
```json
{
  "success": true,
  "chart_id": 123456789
}
```

---

### list_charts

Lists all charts in a spreadsheet, optionally filtered by sheet.

**Required Parameters:**
- `spreadsheet_id` (string) - The spreadsheet ID

**Optional Parameters:**
- `sheet_id` (integer) - Filter results to a specific sheet

**Example:**
```json
{
  "spreadsheet_id": "1oIpG1PBOo-I1FZnJN2mS5TnuSDg4ZeBU6F-bL6y49g8"
}
```

**Returns:**
```json
{
  "charts": [
    {
      "chart_id": 123456789,
      "sheet_id": 0,
      "sheet_title": "Sheet1",
      "title": "Monthly Sales Trends",
      "chart_type": "LINE",
      "legend_position": "BOTTOM_LEGEND"
    }
  ],
  "count": 1
}
```

---

## Testing

To test the new chart functionality:

1. **Run the test script:**
   ```bash
   cd tests
   python test_chart_tools.py
   ```

2. **Or use the MCP client directly** (e.g., Claude Code):
   - Ensure the MCP server is running
   - Call the tools through the MCP protocol

3. **Manual testing via Google Sheets API:**
   - The tools use standard Google Sheets API v4 methods
   - Charts can be verified by opening the spreadsheet in Google Sheets

## Implementation Details

### Code Locations
- Tool definitions: `src/google_sheets_mcp/tools.py` lines 765-890
- Execution logic: `src/google_sheets_mcp/tools.py` starting at line 1452

### API Methods Used
- `create_chart`: Uses `addChart` request in batchUpdate
- `update_chart`: Uses `updateChartSpec` request in batchUpdate
- `delete_chart`: Uses `deleteEmbeddedObject` request in batchUpdate
- `list_charts`: Uses `spreadsheets.get()` with field filtering

### Error Handling
- All tools include proper error handling for API errors
- `update_chart` specifically handles "chart not found" scenarios
- Returns informative error messages for debugging

## Common Use Cases

### 1. Creating a Monthly Sales Chart
```json
{
  "tool": "create_chart",
  "arguments": {
    "spreadsheet_id": "YOUR_SPREADSHEET_ID",
    "sheet_id": 0,
    "chart_type": "LINE",
    "title": "Monthly Sales",
    "data_range": {
      "sheet_id": 0,
      "start_row": 0,
      "end_row": 13,
      "start_column": 0,
      "end_column": 2
    }
  }
}
```

### 2. Changing Chart Type
```json
{
  "tool": "update_chart",
  "arguments": {
    "spreadsheet_id": "YOUR_SPREADSHEET_ID",
    "chart_id": 123456789,
    "chart_type": "COLUMN"
  }
}
```

### 3. Listing All Charts
```json
{
  "tool": "list_charts",
  "arguments": {
    "spreadsheet_id": "YOUR_SPREADSHEET_ID"
  }
}
```
