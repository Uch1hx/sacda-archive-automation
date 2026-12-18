# SACDA Archive Automation

Python tools I built while working as a Research Assistant at the University of the Fraser Valley's South Asian Studies Institute (SASI), digitizing material for the South Asian Canadian Digital Archive (SACDA).

## Why I built this

Every scanned item in the archive needed the same steps done by hand: convert the TIFF master, make smaller working and access copies, compress the files, rename everything to the archive's convention, and file it in the right folder structure. Done manually, one batch could eat hours.

Nobody asked me to automate it. I taught myself enough Python to do it, and these scripts are the result. Each one runs on a whole folder at once instead of file by file.

## What's here

### `app/` - A2M8 desktop app

A PyQt5 desktop app that wraps the most-used tools behind buttons, so anyone on the team could run them without touching code: Add Logo, Image Compressor, Masters Creator, TIF to JPG, Working Files Creator, and Mass Rename.

### `scripts/` - the automation scripts

| Script | What it does |
| --- | --- |
| `masters_creator.py` | Creates archival master copies from scans |
| `originals_maker.py` | Builds the originals folder structure |
| `working_files_creator.py` | Creates smaller working copies for day-to-day use |
| `access_creator.py` | Creates access copies for public viewing |
| `masterfix.py` | Fixes master files that did not meet spec |
| `tif2jpg.py` | Batch converts TIFF scans to JPEG |
| `tif2pdf.py` | Batch converts TIFF scans to PDF |
| `jpeg_to_pdf.py` | Combines JPEGs into PDFs |
| `image_compressor.py` | Batch compresses images |
| `pdfcompressor.py` | Compresses PDFs |
| `audio_compressor.py` | Compresses audio files |
| `all_audio_comp.py` | Batch audio compression across folders |
| `video_compress.py` | Compresses video files |
| `mass_rename.py` | Renames files in bulk to the archive convention |
| `folder_rename.py` | Renames folders in bulk |
| `originals_rename.py` | Renames originals to match their records |
| `add_logo.py` | Adds the archive logo to images in bulk |

## Tech

Python, Pillow, PyMuPDF, PyPDF2, pandas, pydub, PyQt5.

## About

Built 2022-2023 while digitizing for SACDA at UFV. The archive is at [sacda.ca](https://sacda.ca).
