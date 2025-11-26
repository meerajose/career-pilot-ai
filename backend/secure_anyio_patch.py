"""
Security patch to disable anyio.to_process module to prevent pickle vulnerabilities.
Apply this patch early in your application startup.
"""

import sys
import warnings


class DisabledToProcessModule:
    """Replacement module that raises an error when imported."""
    
    def __getattr__(self, name):
        raise ImportError(
            "anyio.to_process has been disabled for security reasons. "
            "Pickle-based process communication poses a security risk. "
            "Use anyio.to_thread for thread-based concurrency instead."
        )


def patch_anyio_to_process():
    """
    Patches anyio.to_process to prevent its use and associated pickle vulnerabilities.
    Call this function early in your application startup.
    """
    # Replace the to_process module with our disabled version
    sys.modules['anyio.to_process'] = DisabledToProcessModule()
    
    # Also block direct imports
    import anyio
    if hasattr(anyio, 'to_process'):
        delattr(anyio, 'to_process')
    
    warnings.warn(
        "anyio.to_process has been disabled for security reasons. "
        "Use anyio.to_thread for safe concurrency.",
        UserWarning,
        stacklevel=2
    )


# Auto-apply the patch when this module is imported
patch_anyio_to_process()