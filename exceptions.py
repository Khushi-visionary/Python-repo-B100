"""Custom exceptions used by the retail system."""


class RetailError(Exception):
    """Base class for all retail-related errors."""


class ProductNotFoundError(RetailError):
    """Raised when a product SKU does not exist."""


class SupplierNotFoundError(RetailError):
    """Raised when a supplier ID does not exist."""


class InsufficientStockError(RetailError):
    """Raised when a sale needs more units than are in stock."""


class DuplicateRecordError(RetailError):
    """Raised when adding a product or supplier that already exists."""
