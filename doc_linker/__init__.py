"""Cross-reference linker that detects broken links, orphaned docs, and automatically adds cross-references between related documentation pages"""

from .core import DocLinker

__all__ = ["DocLinker"]
__version__ = "1.0.0"
