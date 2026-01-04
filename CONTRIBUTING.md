### Contributing to NuraRecord

First off, thanks for taking the time to contribute! 🎉

The following is a set of guidelines for contributing to NuraRecord. These are mostly guidelines, not rules. Use your best judgment and feel free to propose changes to this document in a pull request.

## How Can I Contribute?

### Reporting Bugs
This section guides you through submitting a bug report.
* Use a clear and descriptive title for the issue to identify the problem.
* Describe the exact steps which reproduce the problem.
* Check the `logs/` folder and include any relevant error messages.

### Pull Requests
1.  Fork the repo and create your branch from `main`.
2.  If you've added code that should be tested, add tests.
3.  Ensure the test suite passes.
4.  Make sure your code follows the existing style (Python PEP 8).
5.  Issue that pull request!

## Development Setup
1.  Clone the repo.
2.  Install dependencies: `pip install -r requirements.txt` (if available) or manual install.
3.  Run `src/utils/health_check.py` to verify your environment.

## Style Guide
* We use standard Python logging instead of `print()`.
* UI code resides in `src/ui/`.
* Core logic resides in `src/core/`.