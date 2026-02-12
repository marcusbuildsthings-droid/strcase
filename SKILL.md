# strcase-cli

String case converter. Convert between camelCase, snake_case, kebab-case, PascalCase, and 8 more styles.

## Install
```bash
pip install strcase-cli
```

## Commands

| Command | Description |
|---------|-------------|
| `strcase snake TEXT` | to_snake_case |
| `strcase camel TEXT` | toCamelCase |
| `strcase pascal TEXT` | ToPascalCase |
| `strcase kebab TEXT` | to-kebab-case |
| `strcase screaming TEXT` | TO_SCREAMING_CASE |
| `strcase dot TEXT` | to.dot.case |
| `strcase path TEXT` | to/path/case |
| `strcase title TEXT` | To Title Case |
| `strcase sentence TEXT` | To sentence case |
| `strcase flat TEXT` | toflatcase |
| `strcase cobol TEXT` | TO-COBOL-CASE |
| `strcase train TEXT` | To-Train-Case |
| `strcase all TEXT` | Show all conversions |
| `strcase detect TEXT` | Detect input style |
| `strcase types` | List styles with examples |

## Flags
- `--json` — JSON output on all commands
- `-f FILE` — Read input lines from file
- Stdin supported (pipe)

## Examples
```bash
strcase snake "myVariableName"           # my_variable_name
strcase camel "MY_CONSTANT"             # myConstant
strcase all "getUserById" --json        # All conversions as JSON
echo -e "fooBar\nbazQux" | strcase snake  # Batch via stdin
```
