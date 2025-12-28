"""Output formatters for token-optimized responses (TOON FORMAT)."""

from enum import Enum
from typing import Any


class OutputFormat(Enum):
    """Available output format types."""

    MINIMAL = "minimal"  # Absolute minimum data, max token savings
    COMPACT = "compact"  # Essential data with abbreviated keys
    STANDARD = "standard"  # Readable but efficient
    DETAILED = "detailed"  # Full verbose output (default)


class TOONFormatter:
    """Token-Optimized Output Notation formatter."""

    def __init__(self, format_type: OutputFormat = OutputFormat.COMPACT):
        self.format_type = format_type

    def format_response(self, tool_name: str, result: dict[str, Any]) -> dict[str, Any]:
        """Format tool response based on configured output format."""
        formatter_method = getattr(self, f"_format_{tool_name}", None)
        if formatter_method:
            return formatter_method(result)
        return result

    def _format_create_spreadsheet(self, result: dict[str, Any]) -> dict[str, Any]:
        """Format create_spreadsheet response."""
        if self.format_type == OutputFormat.MINIMAL:
            return {"id": result["spreadsheet_id"]}
        elif self.format_type == OutputFormat.COMPACT:
            return {"id": result["spreadsheet_id"], "url": result["spreadsheet_url"]}
        elif self.format_type == OutputFormat.STANDARD:
            return {
                "id": result["spreadsheet_id"],
                "url": result["spreadsheet_url"],
                "title": result["title"],
            }
        return result

    def _format_get_spreadsheet(self, result: dict[str, Any]) -> dict[str, Any]:
        """Format get_spreadsheet response."""
        if self.format_type == OutputFormat.MINIMAL:
            return {"sheets": [s["title"] for s in result["sheets"]]}
        elif self.format_type == OutputFormat.COMPACT:
            return {
                "title": result["title"],
                "sheets": [{"id": s["sheet_id"], "name": s["title"]} for s in result["sheets"]],
            }
        elif self.format_type == OutputFormat.STANDARD:
            return {
                "id": result["spreadsheet_id"],
                "title": result["title"],
                "sheets": [
                    {
                        "id": s["sheet_id"],
                        "name": s["title"],
                        "rows": s["row_count"],
                        "cols": s["column_count"],
                    }
                    for s in result["sheets"]
                ],
            }
        return result

    def _format_read_range(self, result: dict[str, Any]) -> dict[str, Any]:
        """Format read_range response."""
        if self.format_type == OutputFormat.MINIMAL:
            return {"v": result.get("values", [])}
        elif self.format_type == OutputFormat.COMPACT:
            return {"values": result.get("values", [])}
        elif self.format_type == OutputFormat.STANDARD:
            return {"range": result.get("range"), "values": result.get("values", [])}
        return result

    def _format_write_range(self, result: dict[str, Any]) -> dict[str, Any]:
        """Format write_range response."""
        if self.format_type == OutputFormat.MINIMAL:
            return {"cells": result.get("updated_cells", 0)}
        elif self.format_type == OutputFormat.COMPACT:
            return {"cells": result.get("updated_cells", 0), "rows": result.get("updated_rows", 0)}
        elif self.format_type == OutputFormat.STANDARD:
            return {
                "range": result.get("updated_range"),
                "rows": result.get("updated_rows"),
                "cells": result.get("updated_cells"),
            }
        return result

    def _format_append_rows(self, result: dict[str, Any]) -> dict[str, Any]:
        """Format append_rows response."""
        if self.format_type == OutputFormat.MINIMAL:
            return {"rows": result.get("updated_rows", 0)}
        elif self.format_type == OutputFormat.COMPACT:
            return {"rows": result.get("updated_rows", 0), "cells": result.get("updated_cells", 0)}
        elif self.format_type == OutputFormat.STANDARD:
            return {
                "range": result.get("updated_range"),
                "rows": result.get("updated_rows"),
                "cells": result.get("updated_cells"),
            }
        return result

    def _format_clear_range(self, result: dict[str, Any]) -> dict[str, Any]:
        """Format clear_range response."""
        if self.format_type == OutputFormat.MINIMAL:
            return {"ok": True}
        elif self.format_type == OutputFormat.COMPACT:
            return {"cleared": result.get("cleared_range")}
        return result

    def _format_add_sheet(self, result: dict[str, Any]) -> dict[str, Any]:
        """Format add_sheet response."""
        if self.format_type == OutputFormat.MINIMAL:
            return {"id": result.get("sheet_id")}
        elif self.format_type == OutputFormat.COMPACT:
            return {"id": result.get("sheet_id"), "name": result.get("title")}
        return result

    def _format_delete_sheet(self, result: dict[str, Any]) -> dict[str, Any]:
        """Format delete_sheet response."""
        if self.format_type == OutputFormat.MINIMAL:
            return {"ok": True}
        elif self.format_type == OutputFormat.COMPACT:
            return {"deleted": result.get("sheet_id")}
        return result

    def _format_format_cells(self, result: dict[str, Any]) -> dict[str, Any]:
        """Format format_cells response."""
        if self.format_type in (OutputFormat.MINIMAL, OutputFormat.COMPACT):
            return {"ok": True}
        return result

    def _format_batch_update(self, result: dict[str, Any]) -> dict[str, Any]:
        """Format batch_update response."""
        if self.format_type == OutputFormat.MINIMAL:
            return {"cells": result.get("total_updated_cells", 0)}
        elif self.format_type == OutputFormat.COMPACT:
            return {
                "cells": result.get("total_updated_cells", 0),
                "rows": result.get("total_updated_rows", 0),
            }
        elif self.format_type == OutputFormat.STANDARD:
            return {
                "cells": result.get("total_updated_cells"),
                "rows": result.get("total_updated_rows"),
                "sheets": result.get("total_updated_sheets"),
            }
        return result

    def _format_read_formulas(self, result: dict[str, Any]) -> dict[str, Any]:
        """Format read_formulas response."""
        if self.format_type == OutputFormat.MINIMAL:
            return {"f": result.get("formulas", [])}
        elif self.format_type == OutputFormat.COMPACT:
            return {"formulas": result.get("formulas", [])}
        return result

    def _format_write_formulas(self, result: dict[str, Any]) -> dict[str, Any]:
        """Format write_formulas response."""
        if self.format_type == OutputFormat.MINIMAL:
            return {"cells": result.get("updated_cells", 0)}
        elif self.format_type == OutputFormat.COMPACT:
            return {"cells": result.get("updated_cells", 0), "rows": result.get("updated_rows", 0)}
        return result

    def _format_create_named_range(self, result: dict[str, Any]) -> dict[str, Any]:
        """Format create_named_range response."""
        if self.format_type == OutputFormat.MINIMAL:
            return {"id": result.get("named_range_id")}
        elif self.format_type == OutputFormat.COMPACT:
            return {"id": result.get("named_range_id"), "name": result.get("name")}
        return result

    def _format_list_named_ranges(self, result: dict[str, Any]) -> dict[str, Any]:
        """Format list_named_ranges response."""
        if self.format_type == OutputFormat.MINIMAL:
            return {"ranges": [nr["name"] for nr in result.get("named_ranges", [])]}
        elif self.format_type == OutputFormat.COMPACT:
            return {
                "ranges": [
                    {"id": nr["id"], "name": nr["name"]} for nr in result.get("named_ranges", [])
                ]
            }
        return result

    def _format_delete_named_range(self, result: dict[str, Any]) -> dict[str, Any]:
        """Format delete_named_range response."""
        if self.format_type in (OutputFormat.MINIMAL, OutputFormat.COMPACT):
            return {"ok": True}
        return result

    def _format_format_cells_advanced(self, result: dict[str, Any]) -> dict[str, Any]:
        """Format format_cells_advanced response."""
        if self.format_type in (OutputFormat.MINIMAL, OutputFormat.COMPACT):
            return {"ok": True}
        return result

    def _format_set_data_validation(self, result: dict[str, Any]) -> dict[str, Any]:
        """Format set_data_validation response."""
        if self.format_type in (OutputFormat.MINIMAL, OutputFormat.COMPACT):
            return {"ok": True}
        return result

    def _format_insert_dimension(self, result: dict[str, Any]) -> dict[str, Any]:
        """Format insert_dimension response."""
        if self.format_type == OutputFormat.MINIMAL:
            return {"ok": True}
        elif self.format_type == OutputFormat.COMPACT:
            return {"count": result.get("count")}
        return result

    def _format_delete_dimension(self, result: dict[str, Any]) -> dict[str, Any]:
        """Format delete_dimension response."""
        if self.format_type == OutputFormat.MINIMAL:
            return {"ok": True}
        elif self.format_type == OutputFormat.COMPACT:
            return {"count": result.get("count")}
        return result

    def _format_auto_resize_dimensions(self, result: dict[str, Any]) -> dict[str, Any]:
        """Format auto_resize_dimensions response."""
        if self.format_type in (OutputFormat.MINIMAL, OutputFormat.COMPACT):
            return {"ok": True}
        return result

    def _format_find_replace(self, result: dict[str, Any]) -> dict[str, Any]:
        """Format find_replace response."""
        if self.format_type == OutputFormat.MINIMAL:
            return {"count": result.get("occurrences_changed", 0)}
        elif self.format_type == OutputFormat.COMPACT:
            return {"changed": result.get("occurrences_changed", 0)}
        return result

    def _format_duplicate_sheet(self, result: dict[str, Any]) -> dict[str, Any]:
        """Format duplicate_sheet response."""
        if self.format_type == OutputFormat.MINIMAL:
            return {"id": result.get("sheet_id")}
        elif self.format_type == OutputFormat.COMPACT:
            return {"id": result.get("sheet_id"), "name": result.get("title")}
        return result

    def _format_sort_range(self, result: dict[str, Any]) -> dict[str, Any]:
        """Format sort_range response."""
        if self.format_type in (OutputFormat.MINIMAL, OutputFormat.COMPACT):
            return {"ok": True}
        return result

    def _format_merge_cells(self, result: dict[str, Any]) -> dict[str, Any]:
        """Format merge_cells response."""
        if self.format_type in (OutputFormat.MINIMAL, OutputFormat.COMPACT):
            return {"ok": True}
        return result

    def _format_unmerge_cells(self, result: dict[str, Any]) -> dict[str, Any]:
        """Format unmerge_cells response."""
        if self.format_type in (OutputFormat.MINIMAL, OutputFormat.COMPACT):
            return {"ok": True}
        return result


def get_formatter(format_type: str = "compact") -> TOONFormatter:
    """Get a formatter instance for the specified format type."""
    try:
        fmt = OutputFormat(format_type.lower())
    except ValueError:
        fmt = OutputFormat.COMPACT
    return TOONFormatter(fmt)
