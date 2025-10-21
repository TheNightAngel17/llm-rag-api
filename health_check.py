#!/usr/bin/env python3
"""
Health check script for PrivateGPT RAG proxy services.
Checks if all services are running and accessible.
"""

import sys
import time
import requests
from urllib.parse import urlparse

# Service endpoints
SERVICES = {
    "PrivateGPT API": "http://localhost:8001/health",
    "PrivateGPT OpenAI API": "http://localhost:8001/v1/models",
    "Qdrant": "http://localhost:6333/health",
}

def check_service(name, url, timeout=5):
    """Check if a service is responding."""
    try:
        response = requests.get(url, timeout=timeout)
        if response.status_code == 200:
            return True, "OK", response.status_code
        else:
            return False, f"HTTP {response.status_code}", response.status_code
    except requests.exceptions.ConnectionError:
        return False, "Connection refused", None
    except requests.exceptions.Timeout:
        return False, "Timeout", None
    except Exception as e:
        return False, str(e), None

def check_all_services(verbose=True):
    """Check all services and return status."""
    if verbose:
        print("=" * 60)
        print("PrivateGPT RAG Proxy - Health Check")
        print("=" * 60 + "\n")
    
    results = {}
    all_healthy = True
    
    for name, url in SERVICES.items():
        if verbose:
            print(f"Checking {name}...")
            print(f"  URL: {url}")
        
        is_healthy, message, status_code = check_service(name, url)
        results[name] = (is_healthy, message, status_code)
        
        if is_healthy:
            if verbose:
                print(f"  ✓ Status: {message}")
        else:
            all_healthy = False
            if verbose:
                print(f"  ✗ Status: {message}")
        
        if verbose:
            print()
    
    return all_healthy, results

def print_summary(results):
    """Print summary of health check results."""
    print("=" * 60)
    print("Summary")
    print("=" * 60)
    
    healthy_count = sum(1 for is_healthy, _, _ in results.values() if is_healthy)
    total_count = len(results)
    
    print(f"\nServices: {healthy_count}/{total_count} healthy\n")
    
    for name, (is_healthy, message, _) in results.items():
        status = "✓" if is_healthy else "✗"
        print(f"  {status} {name}: {message}")
    
    print()

def wait_for_services(max_attempts=30, delay=2):
    """Wait for services to become healthy."""
    print("=" * 60)
    print("Waiting for services to start...")
    print("=" * 60 + "\n")
    
    for attempt in range(1, max_attempts + 1):
        print(f"Attempt {attempt}/{max_attempts}...", end=" ", flush=True)
        
        all_healthy, results = check_all_services(verbose=False)
        
        if all_healthy:
            print("✓ All services are healthy!")
            print()
            print_summary(results)
            return True
        else:
            healthy_count = sum(1 for is_healthy, _, _ in results.values() if is_healthy)
            total_count = len(results)
            print(f"({healthy_count}/{total_count} healthy)")
            
            if attempt < max_attempts:
                time.sleep(delay)
    
    print("\n✗ Timeout: Not all services became healthy")
    print()
    _, results = check_all_services(verbose=False)
    print_summary(results)
    return False

def main():
    """Main health check routine."""
    import argparse
    
    parser = argparse.ArgumentParser(
        description="Health check for PrivateGPT RAG proxy services"
    )
    parser.add_argument(
        "--wait",
        action="store_true",
        help="Wait for services to become healthy"
    )
    parser.add_argument(
        "--max-attempts",
        type=int,
        default=30,
        help="Maximum number of attempts when waiting (default: 30)"
    )
    parser.add_argument(
        "--delay",
        type=int,
        default=2,
        help="Delay between attempts in seconds (default: 2)"
    )
    
    args = parser.parse_args()
    
    if args.wait:
        success = wait_for_services(
            max_attempts=args.max_attempts,
            delay=args.delay
        )
    else:
        all_healthy, results = check_all_services(verbose=True)
        print_summary(results)
        success = all_healthy
    
    if success:
        print("✓ All services are healthy and ready!")
        print("\nYou can now:")
        print("1. Ingest documents: python examples/ingest_documents.py")
        print("2. Run examples: python examples/basic_openai_example.py")
        print("3. Use the API at: http://localhost:8001/v1")
        return 0
    else:
        print("✗ Some services are not healthy")
        print("\nTroubleshooting:")
        print("1. Check if services are running: docker-compose ps")
        print("2. View logs: docker-compose logs")
        print("3. Restart services: docker-compose restart")
        print("4. Check .env file has valid API keys")
        return 1

if __name__ == "__main__":
    sys.exit(main())
