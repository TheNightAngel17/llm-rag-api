#!/usr/bin/env python3
"""
Validation script to check if the setup is correct.
Run this to verify all files are in place before starting services.
"""

import os
import sys
from pathlib import Path

def check_file(filepath, description):
    """Check if a file exists."""
    if Path(filepath).exists():
        print(f"✓ {description}: {filepath}")
        return True
    else:
        print(f"✗ {description}: {filepath} NOT FOUND")
        return False

def check_directory(dirpath, description):
    """Check if a directory exists."""
    if Path(dirpath).exists() and Path(dirpath).is_dir():
        print(f"✓ {description}: {dirpath}")
        return True
    else:
        print(f"✗ {description}: {dirpath} NOT FOUND")
        return False

def validate_yaml(filepath):
    """Validate YAML syntax."""
    try:
        import yaml
        with open(filepath) as f:
            yaml.safe_load(f)
        print(f"✓ Valid YAML: {filepath}")
        return True
    except Exception as e:
        print(f"✗ Invalid YAML: {filepath} - {e}")
        return False

def validate_python(filepath):
    """Validate Python syntax."""
    try:
        import py_compile
        py_compile.compile(filepath, doraise=True)
        return True
    except Exception as e:
        print(f"✗ Invalid Python: {filepath} - {e}")
        return False

def main():
    """Run all validation checks."""
    print("=" * 60)
    print("LLM RAG API Setup Validation")
    print("=" * 60 + "\n")
    
    all_checks = []
    
    # Check required files
    print("Checking required files...")
    all_checks.append(check_file("docker-compose.yml", "Docker Compose config"))
    all_checks.append(check_file("settings.yaml", "PrivateGPT settings"))
    all_checks.append(check_file(".env.example", "Environment template"))
    all_checks.append(check_file("requirements.txt", "Python requirements"))
    all_checks.append(check_file("README.md", "Main README"))
    all_checks.append(check_file("QUICK_START.md", "Quick Start guide"))
    all_checks.append(check_file("Makefile", "Makefile"))
    all_checks.append(check_file(".gitignore", "Git ignore file"))
    print()
    
    # Check directories
    print("Checking directories...")
    all_checks.append(check_directory("examples", "Examples directory"))
    all_checks.append(check_directory("local_data", "Local data directory"))
    all_checks.append(check_directory("qdrant_storage", "Qdrant storage directory"))
    print()
    
    # Check example files
    print("Checking example files...")
    all_checks.append(check_file("examples/basic_openai_example.py", "Basic example"))
    all_checks.append(check_file("examples/rag_context_example.py", "RAG example"))
    all_checks.append(check_file("examples/ingest_documents.py", "Ingestion script"))
    all_checks.append(check_file("examples/README.md", "Examples README"))
    print()
    
    # Validate YAML files
    print("Validating YAML syntax...")
    all_checks.append(validate_yaml("docker-compose.yml"))
    all_checks.append(validate_yaml("settings.yaml"))
    print()
    
    # Validate Python files
    print("Validating Python syntax...")
    all_checks.append(validate_python("examples/basic_openai_example.py"))
    all_checks.append(validate_python("examples/rag_context_example.py"))
    all_checks.append(validate_python("examples/ingest_documents.py"))
    print()
    
    # Check environment file
    print("Checking environment setup...")
    if Path(".env").exists():
        print("✓ .env file exists")
        print("  Make sure you've added your API keys!")
    else:
        print("⚠️  .env file not found")
        print("  Run: cp .env.example .env")
        print("  Then edit .env and add your API keys")
    print()
    
    # Summary
    print("=" * 60)
    print("Validation Summary")
    print("=" * 60)
    
    passed = sum(all_checks)
    total = len(all_checks)
    
    print(f"Passed: {passed}/{total} checks")
    
    if all(all_checks):
        print("\n✓ All checks passed! Your setup is ready.")
        print("\nNext steps:")
        print("1. Edit .env and add your API keys")
        print("2. Start services: docker-compose up -d")
        print("3. Install dependencies: pip install -r requirements.txt")
        print("4. Ingest documents: python examples/ingest_documents.py")
        print("5. Run examples: python examples/basic_openai_example.py")
        return 0
    else:
        print("\n✗ Some checks failed. Please fix the issues above.")
        return 1

if __name__ == "__main__":
    sys.exit(main())
