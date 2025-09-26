"""
DPI Impact Engine Client

A Python client for interacting with the DPI Impact Engine API.
"""

import json
from typing import Optional, Dict, Any
from enum import Enum
import requests
from urllib.parse import urljoin


class HTTPMethod(Enum):
    GET = "GET"
    POST = "POST"
    PUT = "PUT"
    DELETE = "DELETE"
    PATCH = "PATCH"


class DPIClientException(Exception):
    """Base exception for DPI client errors."""
    pass


class DPIValidationError(DPIClientException):
    """Raised when the server returns a validation error (422)."""
    pass


class DPIConnectionError(DPIClientException):
    """Raised when connection to the server fails."""
    pass


class DPIImpactClient:
    """
    Client for interacting with the DPI Impact Engine API.

    Digital Public Infrastructure for processing environmental and social impact data.
    """

    def __init__(
        self,
        base_url: str = "http://localhost:8000",
        timeout: int = 30,
        headers: Optional[Dict[str, str]] = None
    ):
        """
        Initialize the DPI Impact Engine client.

        Args:
            base_url: The base URL of the API (default: http://localhost:8000)
            timeout: Request timeout in seconds (default: 30)
            headers: Optional custom headers to include in all requests
        """
        self.base_url = base_url.rstrip('/')
        self.timeout = timeout
        self.session = requests.Session()

        # Set default headers
        self.session.headers.update({
            'Content-Type': 'application/json',
            'Accept': 'application/json',
        })

        # Add custom headers if provided
        if headers:
            self.session.headers.update(headers)

    def _request(
        self,
        method: HTTPMethod,
        endpoint: str,
        json_data: Optional[Dict[str, Any]] = None,
        **kwargs
    ) -> requests.Response:
        """
        Make an HTTP request to the API.

        Args:
            method: HTTP method to use
            endpoint: API endpoint path
            json_data: Optional JSON data to send in request body
            **kwargs: Additional arguments to pass to requests

        Returns:
            Response object

        Raises:
            DPIConnectionError: If connection fails
            DPIValidationError: If server returns 422 validation error
            DPIClientException: For other errors
        """
        url = urljoin(self.base_url, endpoint)

        try:
            response = self.session.request(
                method=method.value,
                url=url,
                json=json_data,
                timeout=self.timeout,
                **kwargs
            )

            # Handle validation errors
            if response.status_code == 422:
                try:
                    error_detail = response.json()
                except json.JSONDecodeError:
                    error_detail = response.text
                raise DPIValidationError(f"Validation error: {error_detail}")

            # Raise for other HTTP errors
            response.raise_for_status()

            return response

        except requests.exceptions.ConnectionError as e:
            raise DPIConnectionError(f"Failed to connect to {url}: {str(e)}")
        except requests.exceptions.Timeout as e:
            raise DPIConnectionError(f"Request to {url} timed out: {str(e)}")
        except requests.exceptions.RequestException as e:
            raise DPIClientException(f"Request failed: {str(e)}")

    def root(self) -> Dict[str, Any]:
        """
        Access the root welcome endpoint.

        Returns:
            Response data from the root endpoint
        """
        response = self._request(HTTPMethod.GET, "/")
        return response.json() if response.text else {}

    def health_check(self) -> Dict[str, Any]:
        """
        Check the health status of the API.

        Returns:
            Health status response
        """
        response = self._request(HTTPMethod.GET, "/health")
        return response.json() if response.text else {"status": "ok"}

    def submit_data(self, data: Dict[str, Any]) -> Dict[str, Any]:
        """
        Submit impact data for processing.

        Args:
            data: The impact data to submit. Should be a dictionary
                  that will be wrapped in a 'data' field.

        Returns:
            Response from the server after processing

        Raises:
            DPIValidationError: If the submitted data fails validation
        """
        # The API expects data wrapped in a 'data' field based on the schema
        payload = {"data": data} if data else {}

        response = self._request(
            HTTPMethod.POST,
            "/api/v1/ingest/submit",
            json_data=payload
        )

        return response.json() if response.text else {"status": "submitted"}

    def close(self):
        """Close the client session."""
        self.session.close()

    def __enter__(self):
        """Context manager entry."""
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        """Context manager exit."""
        self.close()


# Convenience functions for quick operations
def quick_health_check(base_url: str = "http://localhost:8000") -> bool:
    """
    Perform a quick health check on the API.

    Args:
        base_url: The base URL of the API

    Returns:
        True if the API is healthy, False otherwise
    """
    try:
        client = DPIImpactClient(base_url=base_url, timeout=5)
        client.health_check()
        client.close()
        return True
    except Exception:
        return False


def submit_impact_data(
    data: Dict[str, Any],
    base_url: str = "http://localhost:8000"
) -> Dict[str, Any]:
    """
    Quick function to submit impact data.

    Args:
        data: The impact data to submit
        base_url: The base URL of the API

    Returns:
        Response from the server
    """
    with DPIImpactClient(base_url=base_url) as client:
        return client.submit_data(data)