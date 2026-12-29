"""This script was developed from a download script used exclusively for VIIRS, which has been generalized for other products"""

import earthaccess
from aerosolobsviz.download_utils import validate_date
from typing import Optional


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


def query_files(
    product: str,
    start_date: str,
    end_date: str,
    version: Optional[str] = None,
    granule_string: Optional[str] = None,
    download: bool = False,
):
    """
    Query files from EarthAccess API
    Inputs:
        product: str - Product short name
        start_date: str - Start date in YYYY-MM-DD format
        end_date: str - End date in YYYY-MM-DD format
        version: Optional[str] - Product version (optional)
        granule_string: Optional[str] - Granule string (optional)
        download: bool - Whether to download the files (default: False)
    Returns:
        results: list - List of matching results from EarthAccess API
    """
    print("Using EarthAccess API...")
    start_date = validate_date(start_date)
    end_date = validate_date(end_date)
    kwargs = {
        "short_name": product,
        "temporal": (start_date, end_date),
        "cloud_hosted": True,
    }

    # Authenticate with earthaccess
    setup_earthdata_auth()

    # Query results
    print("Querying results...")

    # Include version or granule_string only if optional param is set
    if version is not None:
        kwargs["version"] = version
    if granule_string is not None:
        kwargs["granule_name"] = granule_string

    results = earthaccess.search_data(**kwargs)

    if len(results) < 1:
        print("No matching results found. Check input arguments")
        return None, None

    if version:
        folder_name = f"{product}_V{version}_{start_date}_{end_date}"
    else:
        folder_name = f"{product}_{start_date}_{end_date}"
    folder_output = f"output/{folder_name}"
    if download:
        download_files(results, folder_output)

    return results, folder_output


def download_files(results, folder_name):
    # Make sure to not overwrite existing
    try:
        import os

        os.makedirs(folder_name, exist_ok=False)
    except FileExistsError as e:
        print(e)
        return

    files = earthaccess.download(results, folder_name)
    print(f"{len(files)} files downloaded to {folder_name}")
