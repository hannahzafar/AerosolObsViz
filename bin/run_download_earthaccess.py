#!/usr/bin/env python3

import earthaccess
from aerosolobsviz.earthaccess_download import (
    parse_earthaccess_args,
    search_datasets,
    query_files,
    download_earthaccess,
    setup_earthdata_auth,
)

# datasets = search_datasets("PACE_OCI")
# args = parse_earthaccess_args()
# download_earthaccess(args)
# for ds in datasets:
#     umm = ds["umm"]
#     print(f"{umm['ShortName']} (v{umm['Version']}) - {umm['EntryTitle']}")
