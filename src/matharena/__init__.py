"""This module initializes the matharena package."""

from matharena.compat import apply_runtime_patches

apply_runtime_patches()


def hello() -> str:
    """Returns a friendly greeting.

    Returns:
        A string containing a greeting message.
    """
    return "Hello from matharena!"
