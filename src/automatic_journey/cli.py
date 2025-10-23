import sys
import click
import yaml
from .runner import run_journey


@click.command()
@click.argument("file", type=click.Path(exists=True, dir_okay=False))
@click.option("--var", "vars_", multiple=True, help="Variables k=v to inject")
def main(file: str, vars_: tuple[str, ...]) -> None:
    """Run a YAML-defined journey FILE."""
    variables: dict[str, str] = {}
    for item in vars_:
        if "=" not in item:
            raise click.UsageError(f"Invalid --var '{item}', expected k=v")
        k, v = item.split("=", 1)
        variables[k] = v

    with open(file, "r", encoding="utf-8") as f:
        spec = yaml.safe_load(f)

    try:
        run_journey(spec, variables)
    except Exception as exc:  # noqa: BLE001
        click.echo(f"Journey failed: {exc}", err=True)
        raise SystemExit(1) from exc


if __name__ == "__main__":
    main()
