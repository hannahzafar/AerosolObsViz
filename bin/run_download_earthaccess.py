#!/usr/bin/env python3

from aerosolobsviz.earthaccess_download import (
    # setup_earthdata_auth,
    parse_args,
    query_files,
    download_files,
    download_earthaccess,
)

# import earthaccess
# setup_earthdata_auth()
# datasets = earthaccess.search_datasets(
#     instrument="OCI",
#     short_name="PACE_OCI_L2_AER_UAA",
# )
# print(f"Found {len(datasets)} datasets matching the search criteria.")
# for ds in datasets:
#     umm = ds["umm"]
#     print(f"{umm['ShortName']} (v{umm['Version']}) - {umm['EntryTitle']}")

results, folder = query_files()
if results is None:
    exit(1)
"""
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
print(f"Total size of all files: {total_size:.2f} MB ({total_size / (1024):.2f} GB)")
"""

download_files(results[0], folder)
# download_earthaccess()
