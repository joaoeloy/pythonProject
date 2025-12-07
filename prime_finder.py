#!/usr/bin/env python3
"""
Prime Number Finder

A CLI tool that finds and prints all prime numbers up to a given positive integer.
"""

import argparse
import sys


def is_prime(n):
    """
    Check if a number is prime using trial division.

    Args:
        n (int): The number to check

    Returns:
        bool: True if n is prime, False otherwise
    """
    if n < 2:
        return False
    if n == 2:
        return True
    if n % 2 == 0:
        return False

    # Check odd divisors up to sqrt(n)
    i = 3
    while i * i <= n:
        if n % i == 0:
            return False
        i += 2
    return True


def sieve_of_eratosthenes(limit):
    """
    Find all prime numbers up to limit using the Sieve of Eratosthenes algorithm.
    This is more efficient for finding multiple primes.

    Args:
        limit (int): The upper bound (inclusive)

    Returns:
        list: List of all prime numbers up to and including limit
    """
    if limit < 2:
        return []

    # Create a boolean array "prime[0..limit]" and initialize all entries as true
    prime = [True] * (limit + 1)
    prime[0] = prime[1] = False

    p = 2
    while p * p <= limit:
        # If prime[p] is not changed, then it is a prime
        if prime[p]:
            # Update all multiples of p
            for i in range(p * p, limit + 1, p):
                prime[i] = False
        p += 1

    # Collect all numbers that are still marked as prime
    return [num for num in range(limit + 1) if prime[num]]


def find_primes(n):
    """
    Find all prime numbers up to n.

    Args:
        n (int): The upper bound (inclusive)

    Returns:
        list: List of all prime numbers up to and including n
    """
    # Use Sieve of Eratosthenes for better performance
    return sieve_of_eratosthenes(n)


def main():
    """Main entry point for the CLI application."""
    parser = argparse.ArgumentParser(
        description='Find and print all prime numbers up to a given positive integer.',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  %(prog)s 10        Find all primes up to 10
  %(prog)s 100       Find all primes up to 100
  %(prog)s 1000      Find all primes up to 1000
        """
    )

    parser.add_argument(
        'limit',
        type=int,
        help='positive integer upper bound (inclusive)'
    )

    parser.add_argument(
        '-v', '--verbose',
        action='store_true',
        help='display additional information'
    )

    args = parser.parse_args()

    # Validate the input
    if args.limit < 1:
        parser.error("argument limit must be a positive integer (>= 1)")
        sys.exit(1)

    # Find all primes
    primes = find_primes(args.limit)

    # Display results
    if args.verbose:
        print(f"Prime numbers up to {args.limit}:")
        print("-" * 40)

    for prime in primes:
        print(prime)

    if args.verbose:
        print("-" * 40)
        print(f"Total count: {len(primes)}")


if __name__ == "__main__":
    main()
