#!/usr/bin/env python3
from aerosolobsviz.eodag_download import parse_eodag_args, download_eodag

args = parse_eodag_args()
download_eodag(args)
