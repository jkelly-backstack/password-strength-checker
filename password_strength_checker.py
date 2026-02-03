#!/usr/bin/env python3
"""
Password Strength Checker - Analyze password security.
"""

import re
import json
import argparse
from typing import Dict, List


def check_length(password: str) -> Dict:
    """Check password length."""
    length = len(password)
    score = min(length // 4, 5)
    return {
        'length': length,
        'score': score,
        'status': 'weak' if length < 8 else 'medium' if length < 12 else 'strong'
    }


def check_uppercase(password: str) -> Dict:
    """Check for uppercase letters."""
    count = len(re.findall(r'[A-Z]', password))
    return {
        'uppercase_count': count,
        'has_upper': count > 0,
        'score': min(count, 2)
    }


def check_lowercase(password: str) -> Dict:
    """Check for lowercase letters."""
    count = len(re.findall(r'[a-z]', password))
    return {
        'lowercase_count': count,
        'has_lower': count > 0,
        'score': min(count, 2)
    }


def check_numbers(password: str) -> Dict:
    """Check for numbers."""
    count = len(re.findall(r'\d', password))
    return {
        'number_count': count,
        'has_number': count > 0,
        'score': min(count, 2)
    }


def check_special(password: str) -> Dict:
    """Check for special characters."""
    count = len(re.findall(r'[!@#$%^&*(),.?":{}|<>]', password))
    return {
        'special_count': count,
        'has_special': count > 0,
        'score': min(count, 2)
    }


def check_common(password: str) -> List[str]:
    """Check for common patterns."""
    common = ['password', '123456', 'qwerty', 'admin', 'welcome', 'login']
    warnings = []
    p_lower = password.lower()
    for word in common:
        if word in p_lower:
            warnings.append(f"Contains common pattern: {word}")
    if password.isalnum():
        warnings.append("No special characters")
    if len(set(password)) < len(password) // 2:
        warnings.append("Many repeated characters")
    return warnings


def calculate_strength(password: str) -> Dict:
    """Calculate overall password strength."""
    checks = {
        'length': check_length(password),
        'uppercase': check_uppercase(password),
        'lowercase': check_lowercase(password),
        'numbers': check_numbers(password),
        'special': check_special(password),
    }
    
    total_score = sum(c['score'] for c in checks.values())
    max_score = 13
    
    percent = (total_score / max_score) * 100
    if percent < 40:
        rating = 'weak'
    elif percent < 70:
        rating = 'medium'
    elif percent < 90:
        rating = 'strong'
    else:
        rating = 'excellent'
    
    warnings = check_common(password)
    
    return {
        'password': password[:2] + '*' * (len(password) - 2) if len(password) > 2 else '***',
        'score': total_score,
        'max_score': max_score,
        'percent': round(percent, 1),
        'rating': rating,
        'checks': checks,
        'warnings': warnings,
        'suggestions': [] if rating in ['strong', 'excellent'] else [
            'Add more characters',
            'Mix uppercase and lowercase',
            'Include numbers',
            'Add special characters'
        ]
    }


def main():
    parser = argparse.ArgumentParser(
        description="Check password strength"
    )
    parser.add_argument('password', nargs='?', help='Password to check')
    parser.add_argument('-j', '--json', action='store_true', help='JSON output')
    parser.add_argument('-v', '--verbose', action='store_true', help='Show all checks')
    
    args = parser.parse_args()
    
    if not args.password:
        parser.print_help()
        return
    
    result = calculate_strength(args.password)
    
    if args.json:
        print(json.dumps(result, indent=2))
    elif args.verbose:
        print(f"Password: {result['password']}")
        print(f"Score: {result['score']}/{result['max_score']} ({result['percent']}%)")
        print(f"Rating: {result['rating']}")
        print(f"\nChecks:")
        for name, check in result['checks'].items():
            print(f"  {name}: {check}")
        if result['warnings']:
            print(f"\nWarnings:")
            for w in result['warnings']:
                print(f"  - {w}")
    else:
        print(f"{result['rating'].upper()}: {result['percent']}% ({result['score']}/{result['max_score']})")
        if result['warnings']:
            print("Warnings:")
            for w in result['warnings']:
                print(f"  - {w}")


if __name__ == "__main__":
    main()
