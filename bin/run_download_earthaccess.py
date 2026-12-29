#!/usr/bin/env python3

import argparse
import earthaccess
from aerosolobsviz.earthaccess_download import (
    setup_earthdata_auth,
    query_files,
    download_files,
    validate_date,
)


def general_earthaccess_search():
    setup_earthdata_auth()
    datasets = earthaccess.search_datasets(
        instrument="OCI",
        short_name="PACE_OCI_L2_AER_UAA",
    )
    print(f"Found {len(datasets)} datasets matching the search criteria.")
    for ds in datasets:
        umm = ds["umm"]
        print(f"{umm['ShortName']} (v{umm['Version']}) - {umm['EntryTitle']}")


def parse_args():
    """
    Parse command line arguments for target file(s).

    Returns:
    argparse.Namespace: Parsed arguments
    """
    parser = argparse.ArgumentParser(description="Parse earth access input data")

    parser.add_argument(
        "-p",
        "--product",
        type=str,
        required=True,
        help="Product short name",
    )
    parser.add_argument(
        "-v", "--version", type=str, default=None, help="Product version"
    )

    parser.add_argument(
        "-gs",
        "--granule-string",
        type=str,
        default=None,
        help="Granule string",
    )

    parser.add_argument(
        "-s",
        "--start-date",
        type=validate_date,
        required=True,
        help="Start date in YYYY-MM-DD format",
    )

    parser.add_argument(
        "-e",
        "--end-date",
        type=validate_date,
        required=True,
        help="End date in YYYY-MM-DD format",
    )

    return parser.parse_args()


def parse_and_query():
    args = parse_args()
    results, folder = query_files(
        product=args.product,
        start_date=args.start_date,
        end_date=args.end_date,
        version=args.version,
        granule_string=args.granule_string,
        download=False,
    )
    return results, folder


def summarize_results(results, folder):
    print(f"Len results: {len(results):,}")
    print(f"Folder name: {folder}")
    versions = []
    total_size = 0
    for result in results:
        version = result["umm"]["CollectionReference"]["Version"]
        versions.append(version)
        size = result["size"]
        total_size += size

    versions_unique = set(versions)
    print(f"Unique versions found: {versions_unique}")
    print(
        f"Total size of all files: {total_size:.2f} MB ({total_size / (1024):.2f} GB)"
    )


def test_dowload(result, folder):
    download_files(result, folder)


results, folder = parse_and_query()
summarize_results(results, folder)

# if results is not None:
#     test_dowload(results[0], folder)
