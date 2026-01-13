import json
import importlib
from pathlib import Path
from typing import Optional, Callable
from urllib.parse import urlparse

# Path to the mapping file
MAPPING_FILE = Path(__file__).parent.parent / "mapping.json"

def get_module_name(url: str) -> Optional[str]:
    """
    Determines the module name based on the URL and the mapping file.
    """
    try:
        domain = urlparse(url).hostname
        if not domain:
            return None
        domain = domain.lower().lstrip("www.")
    except ValueError:
        return None

    if not MAPPING_FILE.exists():
        return None

    with open(MAPPING_FILE, "r") as f:
        mapping = json.load(f)

    return mapping.get(domain)

def load_bypass_function(module_name: str) -> Optional[Callable[[str], str]]:
    """
    Dynamically loads the 'bypass' function from the specified module.
    """
    try:
        # Import the module dynamically from app.modules
        module = importlib.import_module(f"app.modules.{module_name}")
        if hasattr(module, "bypass"):
            return module.bypass
    except ImportError:
        pass
    return None
