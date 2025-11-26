#!/usr/bin/env python3
"""
Test script to verify that the anyio.to_process security patch is working correctly.
Run this to confirm the pickle vulnerability is mitigated.
"""

def test_to_process_disabled():
    """Test that anyio.to_process is properly disabled"""
    print("🔒 Testing anyio.to_process security patch...")
    
    # Apply our security patch
    import secure_anyio_patch
    
    # Test 1: Direct import should fail
    try:
        from anyio import to_process
        print("❌ SECURITY RISK: anyio.to_process is still accessible!")
        return False
    except ImportError as e:
        print("✅ Direct import blocked:", str(e))
    
    # Test 2: Module access should fail
    try:
        import anyio
        _ = anyio.to_process
        print("❌ SECURITY RISK: anyio.to_process accessible via module!")
        return False
    except (AttributeError, ImportError) as e:
        print("✅ Module access blocked:", str(e))
    
    # Test 3: Verify safe alternatives still work
    try:
        import anyio.to_thread
        print("✅ Safe alternative anyio.to_thread still available")
    except ImportError:
        print("⚠️  Warning: anyio.to_thread not available")
        
    # Test 4: Verify FastAPI still works
    try:
        from fastapi import FastAPI
        app = FastAPI()
        print("✅ FastAPI imports successfully")
    except ImportError as e:
        print("❌ FastAPI broken:", str(e))
        return False
    
    print("\n🎉 All security tests passed! Pickle vulnerability mitigated.")
    return True


if __name__ == "__main__":
    success = test_to_process_disabled()
    exit(0 if success else 1)