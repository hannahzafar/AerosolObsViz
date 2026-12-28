"""This script was developed from a download script used exclusively for VIIRS, which has been generalized for other products"""

import argparse
import earthaccess
from aerosolobsviz.download_utils import validate_date
from typing import Optional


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
    parser.add_argument("-v", "--version", type=str, help="Product version")

    parser.add_argument(
        "-gs",
        "--granule-string",
        type=str,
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


def setup_earthdata_auth():
    """
    Authenticate with NASA Earthdata using standard .netrc file with the host urs.earthdata.nasa.gov.
    Returns: authentication
    """
    try:
        # earthaccess will automatically use .netrc if available
        auth = earthaccess.login(strategy="netrc")
        print("Successfully authenticated Earthdata login")
        return auth
    except Exception:
        print("Check .netrc login credentials for urs.earthdata.nasa.gov")
        return None


def query_files():
    """
    Query files from EarthAccess API
    """
    print("Using EarthAccess API...")
    args = parse_args()
    kwargs = {
        "short_name": args.product,
        "temporal": (args.start_date, args.end_date),
        "cloud_hosted": True,
    }

    # Authenticate with earthaccess
    setup_earthdata_auth()

    # Query results
    print("Querying results...")

    # Include version or granule_string only if optional param is set
    if args.version:
        kwargs["version"] = args.version
    if args.granule_string:
        kwargs["granule_name"] = args.granule_string

    results = earthaccess.search_data(**kwargs)

    if len(results) < 1:
        print("No matching results found. Check input arguments")
        return None, None

    if args.version:
        folder_name = (
            f"{args.product}_V{args.version}_{args.start_date}_{args.end_date}"
        )
    else:
        folder_name = f"{args.product}_{args.start_date}_{args.end_date}"
    folder_output = f"output/{folder_name}"
    return results, folder_output


def download_files(results, folder_name):
    # Make sure to not overwrite existing
    try:
        import os

        os.makedirs(folder_name, exist_ok=False)
    except FileExistsError as e:
        print(e)
        return

    # print(download_folder)
    files = earthaccess.download(results, folder_name)
    print(f"{len(files)} files downloaded to {folder_name}")


def download_earthaccess():
    """Query and download files from EarthAccess API based on command line arguments."""
    results, foldername = query_files()
    if (results, foldername) != (None, None):
        download_files(results, foldername)


if __name__ == "__main__":
    download_earthaccess()
