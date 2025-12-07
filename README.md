# Prime Number Finder

A command-line tool written in Python that efficiently finds and displays all prime numbers up to a given positive integer using the Sieve of Eratosthenes algorithm.

## Features

- **Efficient Algorithm**: Implements the Sieve of Eratosthenes for optimal performance
- **Simple CLI**: Easy-to-use command-line interface with argument validation
- **Verbose Mode**: Optional detailed output with statistics
- **Well-Documented**: Comprehensive code documentation and LaTeX documentation
- **No Dependencies**: Uses only Python standard library

## Requirements

- Python 3.6 or higher
- No external dependencies

## Installation

1. Clone the repository:
```bash
git clone <repository-url>
cd pythonProject
```

2. Make the script executable (optional, Unix/Linux/macOS):
```bash
chmod +x prime_finder.py
```

## Usage

### Basic Usage

```bash
python prime_finder.py <limit>
```

where `<limit>` is a positive integer.

### Examples

Find all primes up to 10:
```bash
python prime_finder.py 10
```

Output:
```
2
3
5
7
```

Find all primes up to 50 with verbose output:
```bash
python prime_finder.py 50 --verbose
```

Output:
```
Prime numbers up to 50:
----------------------------------------
2
3
5
7
11
13
17
19
23
29
31
37
41
43
47
----------------------------------------
Total count: 15
```

### Command-Line Options

- `limit` (required): Positive integer upper bound (inclusive)
- `-h, --help`: Show help message and exit
- `-v, --verbose`: Display additional information including total count

## Algorithm

The tool implements the **Sieve of Eratosthenes**, an ancient and efficient algorithm for finding all primes up to a specified integer. The algorithm works by iteratively marking the multiples of each prime starting from 2.

**Time Complexity**: O(n log log n)
**Space Complexity**: O(n)

## Documentation

Comprehensive LaTeX documentation is available in the `docs/` directory. The documentation includes:

- Introduction and motivation
- Detailed algorithm explanation with mathematical foundations
- Usage examples and error handling
- Implementation details and design decisions

### Compiling Documentation

To compile the LaTeX documentation:

```bash
cd docs
pdflatex main.tex
pdflatex main.tex  # Run twice for table of contents
```

Or import the `.tex` files into Overleaf for online editing and compilation.

## Project Structure

```
pythonProject/
├── prime_finder.py      # Main Python script
├── docs/                # LaTeX documentation
│   ├── main.tex        # Main document
│   ├── introduction.tex # Introduction section
│   ├── algorithm.tex   # Algorithm explanation
│   ├── usage.tex       # Usage guide
│   └── implementation.tex # Implementation details
├── .gitignore          # Git ignore file
└── README.md           # This file
```

## Examples of Performance

The algorithm is highly efficient:

- n = 100: ~25 primes found instantly
- n = 1,000: ~168 primes found instantly
- n = 10,000: ~1,229 primes found in milliseconds
- n = 100,000: ~9,592 primes found in ~0.1 seconds
- n = 1,000,000: ~78,498 primes found in ~1 second

## License

This project is provided as-is for educational purposes.

## Contributing

Contributions are welcome! Please feel free to submit issues or pull requests.

## Author

Created as a demonstration of efficient prime number generation algorithms.