"""CLI for strcase."""
import json
import sys

import click

from .converter import CONVERTERS, convert_all, detect_case, tokenize


def _read_input(text: str | None, file: str | None) -> list[str]:
    """Get input strings from args, stdin, or file."""
    if file:
        with open(file) as f:
            return [line.rstrip('\n') for line in f if line.strip()]
    if text:
        return [text]
    if not sys.stdin.isatty():
        return [line.rstrip('\n') for line in sys.stdin if line.strip()]
    raise click.UsageError('Provide TEXT argument, --file, or pipe via stdin.')


def _output(results, as_json: bool):
    if as_json:
        click.echo(json.dumps(results, indent=2))
    elif isinstance(results, list):
        for r in results:
            click.echo(r)
    else:
        click.echo(results)


@click.group()
@click.version_option()
def cli():
    """Convert strings between naming conventions."""


def _make_command(case_name: str, converter):
    @cli.command(name=case_name)
    @click.argument('text', required=False)
    @click.option('-f', '--file', help='Read lines from file')
    @click.option('--json', 'as_json', is_flag=True, help='JSON output')
    def cmd(text, file, as_json):
        f"""Convert to {case_name} case."""
        lines = _read_input(text, file)
        results = [converter(l) for l in lines]
        if as_json:
            _output([{'input': i, 'output': o} for i, o in zip(lines, results)], True)
        else:
            for r in results:
                click.echo(r)
    cmd.__doc__ = f'Convert to {case_name} case.'
    return cmd


for _name, _fn in CONVERTERS.items():
    _make_command(_name, _fn)


@cli.command()
@click.argument('text', required=False)
@click.option('-f', '--file', help='Read lines from file')
@click.option('--json', 'as_json', is_flag=True, help='JSON output')
def all(text, file, as_json):
    """Convert to all case styles at once."""
    lines = _read_input(text, file)
    if as_json:
        _output([{'input': l, **convert_all(l)} for l in lines], True)
    else:
        for l in lines:
            click.echo(f'Input: {l}')
            for name, val in convert_all(l).items():
                click.echo(f'  {name:12s} → {val}')
            click.echo()


@cli.command()
@click.argument('text')
@click.option('--json', 'as_json', is_flag=True, help='JSON output')
def detect(text, as_json):
    """Detect the case style of a string."""
    style = detect_case(text)
    tokens = tokenize(text)
    if as_json:
        _output({'input': text, 'detected': style, 'tokens': tokens}, True)
    else:
        click.echo(f'{style} (tokens: {tokens})')


@cli.command()
def types():
    """List all supported case styles."""
    examples = convert_all('myVariableName')
    for name, ex in examples.items():
        click.echo(f'  {name:12s}  {ex}')
