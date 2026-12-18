import sys
from collections.abc import Generator
from contextlib import contextmanager
from pathlib import Path
from typing import Any, TextIO

import click
from banal import keys_values

from followthemoney import model
from followthemoney.cli.cli import cli
from followthemoney.cli.util import (
    InPath,
    OutPath,
    load_mapping_file,
    path_writer,
    write_entity,
)
from followthemoney.mapping.csv import CSVSource
from followthemoney.mapping.query import QueryMapping
from followthemoney.namespace import Namespace


@contextmanager
def input_file(path: Path) -> Generator[TextIO, None, None]:
    if str(path) == "-":
        yield sys.stdin
        return
    with open(path, "r") as fh:
        yield fh


def mapping_queries(config: Any, dataset: str | None) -> list[tuple[str, Any]]:
    """Pair each query in a mapping file with the dataset name it runs under.

    A file without any queries would silently emit nothing, which usually means
    it is mis-structured (e.g. the dataset name is missing), so fail instead."""
    queries: list[tuple[str, Any]] = []
    for config_dataset, meta in config.items():
        ds = dataset or config_dataset
        for query in keys_values(meta, "queries", "query"):
            queries.append((ds, query))
    if len(queries) == 0:
        raise click.ClickException(
            "No queries found in the mapping file. Each top-level key names a "
            "dataset, with its queries under 'queries' (or 'query')."
        )
    return queries


@cli.command("map", help="Execute a mapping file and emit objects")
@click.option("-o", "--outfile", type=OutPath, default="-")
@click.option("-d", "--dataset", type=str, default=None, help="Dataset name")
@click.option(
    "--sign/--no-sign",
    is_flag=True,
    default=True,
    help="Apply HMAC signature",
)
@click.argument("mapping_yaml", type=click.Path(exists=True, path_type=Path))
def run_mapping(
    outfile: Path, mapping_yaml: Path, dataset: str | None, sign: bool = True
) -> None:
    config = load_mapping_file(mapping_yaml)
    try:
        queries = mapping_queries(config, dataset)
        with path_writer(outfile) as outfh:
            for ds, mapping in queries:
                ns = Namespace(ds)
                entities = model.map_entities(mapping, key_prefix=ds, dataset=ds)
                for entity in entities:
                    if sign:
                        entity = ns.apply(entity)
                    write_entity(outfh, entity)
    except BrokenPipeError:
        raise click.Abort()
    except Exception as exc:  # noqa: BLE001
        raise click.ClickException(str(exc))


@cli.command("map-csv", help="Map CSV data from stdin and emit objects")
@click.option("-i", "--infile", type=InPath, default="-")
@click.option("-o", "--outfile", type=OutPath, default="-")
@click.option("-d", "--dataset", type=str, default=None, help="Dataset name")
@click.option(
    "--sign/--no-sign", is_flag=True, default=True, help="Apply HMAC signature"
)
@click.argument("mapping_yaml", type=click.Path(exists=True, path_type=Path))
def stream_mapping(
    infile: Path, outfile: Path, mapping_yaml: Path, dataset: str | None, sign: bool = True
) -> None:
    queries: list[tuple[str, QueryMapping, CSVSource]] = []
    config = load_mapping_file(mapping_yaml)
    for ds, data in mapping_queries(config, dataset):
        data.pop("database", None)
        data["csv_url"] = "/dev/null"
        query = model.make_mapping(data, key_prefix=ds, dataset=ds)
        source = query.source
        assert isinstance(source, CSVSource)
        queries.append((ds, query, source))

    try:
        with path_writer(outfile) as outfh, input_file(infile) as fh:
            for record in CSVSource.read_csv(fh):
                for ds, query, source in queries:
                    ns = Namespace(ds)
                    if source.check_filters(record):
                        entities = query.map(record)
                        for entity in entities.values():
                            if sign:
                                entity = ns.apply(entity)
                            write_entity(outfh, entity)
    except BrokenPipeError:
        raise click.Abort()
