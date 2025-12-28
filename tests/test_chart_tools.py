"""
Test script for chart functionality in Google Sheets MCP server.

This script demonstrates how to test the new chart tools:
- create_chart
- update_chart
- delete_chart
- list_charts

To run these tests, you'll need to:
1. Have the MCP server running
2. Have a spreadsheet with data (e.g., Monthly Sales data)
3. Know the spreadsheet ID and sheet ID
"""

import asyncio
from google_sheets_mcp.auth import get_sheets_service
from google_sheets_mcp.tools import execute_tool

# Test configuration
SPREADSHEET_ID = "1oIpG1PBOo-I1FZnJN2mS5TnuSDg4ZeBU6F-bL6y49g8"  # MCP Test Spreadsheet
SHEET_ID = 0  # First sheet (usually 0)


async def test_create_chart():
    """Test creating a chart with monthly sales data."""
    print("\n=== Testing create_chart ===")
    
    service = get_sheets_service()
    
    # Create a line chart showing monthly sales trends
    # Assumes data with months in column A (rows 1-13) and sales in column B
    arguments = {
        "spreadsheet_id": SPREADSHEET_ID,
        "sheet_id": SHEET_ID,
        "chart_type": "LINE",
        "title": "Monthly Sales Trends",
        "data_range": {
            "sheet_id": SHEET_ID,
            "start_row": 0,
            "end_row": 13,
            "start_column": 0,
            "end_column": 2,
        },
        "legend_position": "BOTTOM_LEGEND",
        "position": {
            "overlay_position": {
                "anchor_cell": {
                    "sheet_id": SHEET_ID,
                    "row_index": 0,
                    "column_index": 3,
                }
            }
        },
    }
    
    result = await execute_tool(service, "create_chart", arguments)
    print(f"Created chart: {result}")
    return result.get("chart_id")


async def test_list_charts(chart_id=None):
    """Test listing all charts in the spreadsheet."""
    print("\n=== Testing list_charts ===")
    
    service = get_sheets_service()
    
    arguments = {
        "spreadsheet_id": SPREADSHEET_ID,
    }
    
    result = await execute_tool(service, "list_charts", arguments)
    print(f"Charts found: {result}")
    
    if chart_id:
        # Verify the created chart is in the list
        charts = result.get("charts", [])
        found = any(chart.get("chart_id") == chart_id for chart in charts)
        print(f"Created chart (ID: {chart_id}) found in list: {found}")
    
    return result


async def test_update_chart(chart_id):
    """Test updating a chart."""
    print("\n=== Testing update_chart ===")
    
    service = get_sheets_service()
    
    # Update the chart title and type
    arguments = {
        "spreadsheet_id": SPREADSHEET_ID,
        "chart_id": chart_id,
        "title": "Updated Monthly Sales Trends",
        "chart_type": "COLUMN",
        "legend_position": "TOP_LEGEND",
    }
    
    result = await execute_tool(service, "update_chart", arguments)
    print(f"Updated chart: {result}")
    return result


async def test_delete_chart(chart_id):
    """Test deleting a chart."""
    print("\n=== Testing delete_chart ===")
    
    service = get_sheets_service()
    
    arguments = {
        "spreadsheet_id": SPREADSHEET_ID,
        "chart_id": chart_id,
    }
    
    result = await execute_tool(service, "delete_chart", arguments)
    print(f"Deleted chart: {result}")
    return result


async def run_all_tests():
    """Run all chart tool tests in sequence."""
    print("Starting chart tools tests...")
    print(f"Using spreadsheet: {SPREADSHEET_ID}")
    
    try:
        # Test 1: Create a chart
        chart_id = await test_create_chart()
        
        if not chart_id:
            print("ERROR: Failed to create chart. Aborting tests.")
            return
        
        # Test 2: List charts (verify creation)
        await test_list_charts(chart_id)
        
        # Test 3: Update the chart
        await test_update_chart(chart_id)
        
        # Test 4: List charts again (verify update)
        await test_list_charts(chart_id)
        
        # Test 5: Delete the chart
        await test_delete_chart(chart_id)
        
        # Test 6: List charts (verify deletion)
        await test_list_charts()
        
        print("\n=== All tests completed successfully! ===")
        
    except Exception as e:
        print(f"\nERROR during testing: {e}")
        import traceback
        traceback.print_exc()


if __name__ == "__main__":
    # Run the tests
    asyncio.run(run_all_tests())
