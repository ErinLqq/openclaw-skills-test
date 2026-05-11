"""
List Operations Example Module

This module provides various list manipulation functions including:
- Safe list value retrieval
- Multiple methods for finding minimum values
- Practical examples and utilities
"""

from .list_operations import (
    get_list_value,
    get_min_value,
    get_min_value_with_index,
    get_min_value_builtin,
    get_min_value_sorted,
    get_min_custom,
    get_min_nested
)

__all__ = [
    'get_list_value',
    'get_min_value',
    'get_min_value_with_index',
    'get_min_value_builtin',
    'get_min_value_sorted',
    'get_min_custom',
    'get_min_nested'
]

__version__ = '1.0.0'
__author__ = 'OpenClaw Assistant'
__description__ = 'Python List Operations - Comprehensive list manipulation utilities'