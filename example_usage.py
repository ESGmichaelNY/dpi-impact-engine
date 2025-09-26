#!/usr/bin/env python3
"""
Example usage of the DPI Impact Engine Client.

This script demonstrates how to use the client to interact with the API.
"""

from dpi_client import DPIImpactClient, quick_health_check, submit_impact_data
from dpi_client import DPIClientException, DPIValidationError, DPIConnectionError


def basic_usage_example():
    """Demonstrate basic usage of the DPI client."""
    print("=" * 50)
    print("DPI Impact Engine Client - Basic Usage Example")
    print("=" * 50)

    # Initialize the client
    client = DPIImpactClient(base_url="http://localhost:8000")

    try:
        # 1. Check root endpoint
        print("\n1. Checking root endpoint...")
        root_response = client.root()
        print(f"   Root response: {root_response}")

        # 2. Check health
        print("\n2. Checking API health...")
        health_response = client.health_check()
        print(f"   Health status: {health_response}")

        # 3. Submit sample impact data
        print("\n3. Submitting impact data...")
        sample_data = {
            "project_id": "PROJ-2024-001",
            "project_name": "Solar Farm Installation",
            "impact_type": "environmental",
            "metrics": {
                "co2_reduction_tons": 1250.5,
                "energy_generated_mwh": 3500,
                "jobs_created": 25
            },
            "location": {
                "country": "United States",
                "region": "California",
                "coordinates": {
                    "latitude": 37.7749,
                    "longitude": -122.4194
                }
            },
            "timestamp": "2024-01-15T10:30:00Z",
            "status": "active"
        }

        response = client.submit_data(sample_data)
        print(f"   Submission response: {response}")

    except DPIValidationError as e:
        print(f"   Validation error: {e}")
    except DPIConnectionError as e:
        print(f"   Connection error: {e}")
    except DPIClientException as e:
        print(f"   Client error: {e}")
    finally:
        client.close()


def context_manager_example():
    """Demonstrate using the client as a context manager."""
    print("\n" + "=" * 50)
    print("Context Manager Example")
    print("=" * 50)

    # Using context manager for automatic cleanup
    try:
        with DPIImpactClient(base_url="http://localhost:8000") as client:
            print("\n1. Performing health check with context manager...")
            health = client.health_check()
            print(f"   Health status: {health}")

            print("\n2. Submitting multiple data entries...")
            data_entries = [
                {
                    "project_id": "PROJ-2024-002",
                    "project_name": "Wind Turbine Array",
                    "impact_type": "environmental",
                    "metrics": {
                        "co2_reduction_tons": 2100.0,
                        "energy_generated_mwh": 5000
                    }
                },
                {
                    "project_id": "PROJ-2024-003",
                    "project_name": "Community Garden Initiative",
                    "impact_type": "social",
                    "metrics": {
                        "families_served": 150,
                        "food_produced_kg": 3000,
                        "volunteers_engaged": 75
                    }
                }
            ]

            for i, data in enumerate(data_entries, 1):
                print(f"   Submitting entry {i}...")
                response = client.submit_data(data)
                print(f"   Response: {response}")

    except Exception as e:
        print(f"   Error: {e}")


def quick_functions_example():
    """Demonstrate the convenience functions."""
    print("\n" + "=" * 50)
    print("Quick Functions Example")
    print("=" * 50)

    base_url = "http://localhost:8000"

    # Quick health check
    print("\n1. Quick health check...")
    is_healthy = quick_health_check(base_url)
    print(f"   API is {'healthy' if is_healthy else 'not responding'}")

    # Quick data submission
    print("\n2. Quick data submission...")
    try:
        impact_data = {
            "project_id": "PROJ-2024-004",
            "project_name": "Water Purification System",
            "impact_type": "social",
            "metrics": {
                "people_served": 5000,
                "water_processed_liters": 1000000,
                "disease_reduction_percent": 85
            }
        }

        response = submit_impact_data(impact_data, base_url)
        print(f"   Submission successful: {response}")

    except Exception as e:
        print(f"   Submission failed: {e}")


def error_handling_example():
    """Demonstrate error handling capabilities."""
    print("\n" + "=" * 50)
    print("Error Handling Example")
    print("=" * 50)

    # Test with invalid URL
    print("\n1. Testing connection error with invalid URL...")
    try:
        client = DPIImpactClient(base_url="http://invalid-url-12345.com")
        client.health_check()
    except DPIConnectionError as e:
        print(f"   Caught expected connection error: {e}")
    except Exception as e:
        print(f"   Unexpected error: {e}")

    # Test with invalid data (this will depend on actual API validation)
    print("\n2. Testing validation error with invalid data...")
    try:
        with DPIImpactClient(base_url="http://localhost:8000") as client:
            # Intentionally malformed data to trigger validation
            invalid_data = {
                "invalid_field": "This should cause a validation error",
                "missing_required": True
            }
            client.submit_data(invalid_data)
    except DPIValidationError as e:
        print(f"   Caught expected validation error: {e}")
    except DPIConnectionError as e:
        print(f"   Connection error (server may not be running): {e}")
    except Exception as e:
        print(f"   Other error: {e}")


def custom_headers_example():
    """Demonstrate using custom headers."""
    print("\n" + "=" * 50)
    print("Custom Headers Example")
    print("=" * 50)

    # Add custom headers (e.g., for authentication or tracking)
    custom_headers = {
        "X-API-Key": "your-api-key-here",
        "X-Client-Version": "1.0.0",
        "X-Request-ID": "req-123456"
    }

    try:
        client = DPIImpactClient(
            base_url="http://localhost:8000",
            headers=custom_headers,
            timeout=10  # Custom timeout
        )

        print("\n1. Making request with custom headers...")
        response = client.health_check()
        print(f"   Response: {response}")

        client.close()

    except Exception as e:
        print(f"   Error: {e}")


if __name__ == "__main__":
    print("\n" + "=" * 60)
    print(" DPI IMPACT ENGINE CLIENT - EXAMPLES ")
    print("=" * 60)
    print("\nNote: Make sure the API server is running at http://localhost:8000")
    print("      before running these examples.")

    # Run all examples
    basic_usage_example()
    context_manager_example()
    quick_functions_example()
    error_handling_example()
    custom_headers_example()

    print("\n" + "=" * 60)
    print(" EXAMPLES COMPLETE ")
    print("=" * 60)