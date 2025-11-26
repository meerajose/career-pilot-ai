# Security Notes for CareerPilot AI

## Pickle Vulnerability Mitigation (anyio.to_process)

**Issue**: Semgrep flagged pickle usage in `anyio.to_process` module  
**CVE**: Related to pickle deserialization vulnerabilities  
**Risk Level**: High (if exploited)  
**Status**: MITIGATED ✅

### What We Did:

1. **Analysis**: Confirmed that our application doesn't directly use `anyio.to_process`
2. **Prevention**: Created `secure_anyio_patch.py` to disable the `to_process` module entirely
3. **Applied**: Imported the patch in `main.py` to prevent accidental usage
4. **Version Pinning**: Pinned `anyio==3.7.1` in requirements.txt

### Technical Details:

- **Vulnerable Code**: `anyio/to_process.py` uses `pickle.dumps()` and `pickle.loads()` for inter-process communication
- **Our Usage**: FastAPI/Starlette uses `anyio.to_thread` (safe) not `anyio.to_process` (pickle-based)
- **Mitigation**: Patch prevents import/usage of the vulnerable module

### Safe Alternatives We Use:

1. **Thread-based concurrency**: `anyio.to_thread.run_sync()` - No pickle involved
2. **JSON serialization**: For data exchange (already in use)
3. **FastAPI built-ins**: Request/response handling via Pydantic models

### Future Monitoring:

- Monitor anyio updates for pickle removal or safer alternatives
- Consider switching to alternative async libraries if needed
- Regular security scans to catch new vulnerabilities

### Related Files:
- `backend/secure_anyio_patch.py` - Security patch implementation
- `backend/main.py` - Patch applied here
- `backend/requirements.txt` - Version pinning

### Testing:
```python
# This should raise an ImportError after our patch:
try:
    from anyio import to_process
    assert False, "Security patch failed!"
except ImportError:
    print("✅ Security patch working correctly")
```