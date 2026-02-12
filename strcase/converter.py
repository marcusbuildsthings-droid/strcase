"""Core conversion logic."""
import re


def tokenize(s: str) -> list[str]:
    """Split a string into word tokens regardless of input case style."""
    # Replace common separators with space
    s = re.sub(r'[-_./\\]', ' ', s)
    # Insert space before uppercase letters that follow lowercase (camelCase boundaries)
    s = re.sub(r'([a-z\d])([A-Z])', r'\1 \2', s)
    # Insert space between consecutive uppercase and lowercase (e.g., HTMLParser -> HTML Parser)
    s = re.sub(r'([A-Z]+)([A-Z][a-z])', r'\1 \2', s)
    return [w for w in s.split() if w]


def to_snake(s: str) -> str:
    return '_'.join(w.lower() for w in tokenize(s))


def to_camel(s: str) -> str:
    words = tokenize(s)
    if not words:
        return ''
    return words[0].lower() + ''.join(w.capitalize() for w in words[1:])


def to_pascal(s: str) -> str:
    return ''.join(w.capitalize() for w in tokenize(s))


def to_kebab(s: str) -> str:
    return '-'.join(w.lower() for w in tokenize(s))


def to_screaming(s: str) -> str:
    return '_'.join(w.upper() for w in tokenize(s))


def to_dot(s: str) -> str:
    return '.'.join(w.lower() for w in tokenize(s))


def to_path(s: str) -> str:
    return '/'.join(w.lower() for w in tokenize(s))


def to_title(s: str) -> str:
    return ' '.join(w.capitalize() for w in tokenize(s))


def to_sentence(s: str) -> str:
    words = tokenize(s)
    if not words:
        return ''
    return words[0].capitalize() + ' ' + ' '.join(w.lower() for w in words[1:]) if len(words) > 1 else words[0].capitalize()


def to_flat(s: str) -> str:
    return ''.join(w.lower() for w in tokenize(s))


def to_cobol(s: str) -> str:
    return '-'.join(w.upper() for w in tokenize(s))


def to_train(s: str) -> str:
    return '-'.join(w.capitalize() for w in tokenize(s))


CONVERTERS = {
    'snake': to_snake,
    'camel': to_camel,
    'pascal': to_pascal,
    'kebab': to_kebab,
    'screaming': to_screaming,
    'dot': to_dot,
    'path': to_path,
    'title': to_title,
    'sentence': to_sentence,
    'flat': to_flat,
    'cobol': to_cobol,
    'train': to_train,
}


def detect_case(s: str) -> str:
    """Best-effort detection of the current case style."""
    if '_' in s and s == s.upper():
        return 'screaming'
    if '_' in s and s == s.lower():
        return 'snake'
    if '-' in s and s == s.upper():
        return 'cobol'
    if '-' in s and s == s.lower():
        return 'kebab'
    if '-' in s and s[0].isupper():
        return 'train'
    if '.' in s:
        return 'dot'
    if '/' in s:
        return 'path'
    if ' ' in s:
        if s[0].isupper() and all(w[0].isupper() for w in s.split() if w):
            return 'title'
        return 'sentence'
    if s[0].islower() and any(c.isupper() for c in s):
        return 'camel'
    if s[0].isupper() and any(c.isupper() for c in s[1:]):
        return 'pascal'
    return 'unknown'


def convert_all(s: str) -> dict[str, str]:
    """Convert to all styles."""
    return {name: fn(s) for name, fn in CONVERTERS.items()}
