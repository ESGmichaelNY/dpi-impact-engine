#!/usr/bin/env python3
"""
Test script for the DPI Impact Engine Client.

This script tests the client against a running API instance.
"""

import sys
import json
from datetime import datetime
from dpi_client import DPIImpactClient, quick_health_check
from dpi_client import DPIClientException, DPIValidationError, DPIConnectionError


def test_client(base_url: str = "http://localhost:8000"):
    """
    Run tests against the DPI Impact Engine API.

    Args:
        base_url: The base URL of the running API
    """
    print("=" * 60)
    print(f" Testing DPI Impact Engine Client")
    print(f" API URL: {base_url}")
    print("=" * 60)

    all_tests_passed = True

    # Test 1: Quick health check
    print("\n[TEST 1] Quick Health Check")
    print("-" * 40)
    try:
        is_healthy = quick_health_check(base_url)
        if is_healthy:
            print("✓ Quick health check passed")
        else:
            print("✗ Quick health check failed - API not responding")
            all_tests_passed = False
    except Exception as e:
        print(f"✗ Quick health check failed with error: {e}")
        all_tests_passed = False

    # Initialize client for remaining tests
    client = DPIImpactClient(base_url=base_url)

    # Test 2: Root endpoint
    print("\n[TEST 2] Root Endpoint")
    print("-" * 40)
    try:
        response = client.root()
        print(f"✓ Root endpoint returned: {response}")
    except Exception as e:
        print(f"✗ Root endpoint failed: {e}")
        all_tests_passed = False

    # Test 3: Health endpoint
    print("\n[TEST 3] Health Endpoint")
    print("-" * 40)
    try:
        response = client.health_check()
        print(f"✓ Health endpoint returned: {response}")
    except Exception as e:
        print(f"✗ Health endpoint failed: {e}")
        all_tests_passed = False

    # Test 4: Submit valid data
    print("\n[TEST 4] Submit Valid Data")
    print("-" * 40)
    try:
        test_data = {
            "project_id": f"TEST-{datetime.now().strftime('%Y%m%d-%H%M%S')}",
            "project_name": "Test Project",
            "impact_type": "environmental",
            "metrics": {
                "co2_reduction_tons": 100.0,
                "energy_saved_kwh": 5000
            },
            "timestamp": datetime.now().isoformat()
        }

        response = client.submit_data(test_data)
        print(f"✓ Data submission successful")
        print(f"  Response: {response}")
    except DPIValidationError as e:
        print(f"✗ Data submission failed with validation error: {e}")
        all_tests_passed = False
    except Exception as e:
        print(f"✗ Data submission failed: {e}")
        all_tests_passed = False

    # Test 5: Submit empty data
    print("\n[TEST 5] Submit Empty Data")
    print("-" * 40)
    try:
        response = client.submit_data({})
        print(f"✓ Empty data submission handled")
        print(f"  Response: {response}")
    except DPIValidationError as e:
        print(f"⚠ Empty data triggered validation error (expected): {e}")
    except Exception as e:
        print(f"✗ Unexpected error with empty data: {e}")
        all_tests_passed = False

    # Test 6: Context manager
    print("\n[TEST 6] Context Manager")
    print("-" * 40)
    try:
        with DPIImpactClient(base_url=base_url) as ctx_client:
            response = ctx_client.health_check()
            print(f"✓ Context manager works correctly")
            print(f"  Health check in context: {response}")
    except Exception as e:
        print(f"✗ Context manager failed: {e}")
        all_tests_passed = False

    # Test 7: Custom headers
    print("\n[TEST 7] Custom Headers")
    print("-" * 40)
    try:
        custom_client = DPIImpactClient(
            base_url=base_url,
            headers={"X-Test-Header": "test-value"},
            timeout=5
        )
        response = custom_client.health_check()
        print(f"✓ Custom headers client works")
        print(f"  Response: {response}")
        custom_client.close()
    except Exception as e:
        print(f"✗ Custom headers test failed: {e}")
        all_tests_passed = False

    # Test 8: Connection error handling
    print("\n[TEST 8] Connection Error Handling")
    print("-" * 40)
    try:
        error_client = DPIImpactClient(base_url="http://nonexistent-server-12345.local")
        error_client.health_check()
        print(f"✗ Should have raised connection error")
        all_tests_passed = False
    except DPIConnectionError as e:
        print(f"✓ Connection error properly caught")
        print(f"  Error message: {e}")
    except Exception as e:
        print(f"✗ Unexpected error type: {e}")
        all_tests_passed = False

    # Cleanup
    client.close()

    # Summary
    print("\n" + "=" * 60)
    if all_tests_passed:
        print(" ALL TESTS PASSED ✓")
    else:
        print(" SOME TESTS FAILED ✗")
    print("=" * 60)

    return 0 if all_tests_passed else 1


if __name__ == "__main__":
    # Allow custom base URL from command line
    base_url = sys.argv[1] if len(sys.argv) > 1 else "http://localhost:8000"

    print("\nDPI Impact Engine Client Test Suite")
    print("Usage: python test_client.py [base_url]")
    print(f"Using base URL: {base_url}\n")

    exit_code = test_client(base_url)
    sys.exit(exit_code)