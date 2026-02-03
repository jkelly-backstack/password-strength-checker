# Password Strength Checker

Analyze password security from command line.

## Features

- Length analysis
- Character type checking
- Common pattern detection
- Strength scoring
- Improvement suggestions
- Zero dependencies

## Usage

### Check password
```bash
python password_strength_checker.py "MyPass123!"
```

### Verbose output
```bash
python password_strength_checker.py -v "password123"
```

### JSON output
```bash
python password_strength_checker.py -j "SecureP@ssw0rd"
```

## Scoring

| Score | Rating |
|-------|--------|
| 0-40% | WEAK |
| 40-70% | MEDIUM |
| 70-90% | STRONG |
| 90%+ | EXCELLENT |

## Checks Performed

- Length (minimum 8 characters)
- Uppercase letters
- Lowercase letters
- Numbers
- Special characters
- Common patterns

## Use Cases

- Security auditing
- User registration validation
- Policy enforcement
- Personal security checks

## Support

If this tool helps you, consider supporting development:
- GitHub Sponsors: @aidencole
- Ko-fi: ko-fi.com/aidencole
