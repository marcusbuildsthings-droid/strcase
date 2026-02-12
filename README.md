# strcase-cli

Convert strings between naming conventions from the command line.

## Install

```bash
pip install strcase-cli
```

## Usage

```bash
strcase snake "myVariableName"      # my_variable_name
strcase camel "my_variable_name"    # myVariableName
strcase pascal "my-variable-name"   # MyVariableName
strcase kebab "MyVariableName"      # my-variable-name
strcase screaming "myVar"           # MY_VAR
strcase dot "myVar"                 # my.var
strcase title "my_var_name"         # My Var Name
strcase train "myVarName"           # My-Var-Name
strcase cobol "myVarName"           # MY-VAR-NAME
strcase all "myVariableName"        # Show all conversions
strcase detect "my_variable_name"   # snake
strcase types                       # List all styles
```

All commands support `--json` for machine-readable output and `-f FILE` for batch processing.

## For AI Agents

See [SKILL.md](SKILL.md) for agent-optimized documentation.

## License

MIT
