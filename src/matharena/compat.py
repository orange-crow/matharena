"""Runtime compatibility patches for third-party libraries."""


def apply_runtime_patches() -> None:
    """Apply patches needed for the current Python runtime."""
    _patch_multiprocess_resource_tracker()


def _patch_multiprocess_resource_tracker() -> None:
    """Fix multiprocess ResourceTracker on Python 3.12.

    multiprocess>=0.70.12 copies CPython 3.13's ResourceTracker, which calls
    threading.RLock._recursion_count(). Python 3.12's RLock is an immutable
    _thread.RLock without that method, so ResourceTracker.__del__ raises
    AttributeError at interpreter shutdown.
    """
    import os

    import multiprocess.resource_tracker as resource_tracker

    def _stop_locked(
        self,
        close=os.close,
        waitpid=os.waitpid,
        waitstatus_to_exitcode=os.waitstatus_to_exitcode,
    ):
        recursion_count = getattr(self._lock, "_recursion_count", None)
        if recursion_count is not None and recursion_count() > 1:
            return self._reentrant_call_error()
        if self._fd is None:
            return
        if self._pid is None:
            return

        close(self._fd)
        self._fd = None
        waitpid(self._pid, 0)
        self._pid = None

    resource_tracker.ResourceTracker._stop_locked = _stop_locked
