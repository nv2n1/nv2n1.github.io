---
title: "debsbom-repack(1)"
name: "debsbom-repack"
section: "1"
letter: "d"
url: "/docs/linux/man/1-debsbom-repack/"
description: "debsbom-repack – debsbom repack command"
---

<p>debsbom-repack – debsbom repack command</p> <h2>SYNOPSIS</h2>
<pre><code>debsbom repack [-h] [-t {cdx,spdx}] [--compress {no,bzip2,gzip,xz,zstd,lz4}]
               [--apply-patches] [--mtime MTIME] [--dldir DLDIR]
               [--outdir OUTDIR]
               [--format {standard-bom,standard-bom-package}] [--copy]
               [--validate] [--sources] [--binaries]
               bomin bomout</code></pre><h2>DESCRIPTION</h2>
<p>Repack sources and sbom</p>
<p>Repacks the downloaded files into a uniform source archive, merging the referenced source packages into a single archive and optionally applying patches. The layout of the source archive is controlled by the 'format' argument. If an input SBOM is provided and data is passed via stdin, only the packages passed via stdin are resolved and updated in the final SBOM.</p>
<p>Note: The files have to be downloaded first and need to be in the directory specified by 'dldir'.</p> <h2>OPTIONS</h2>
<p><b>Positional Arguments</b></p>
 <dl> 
<dt><b>bomin</b></dt> 
<dd>sbom file(s) to process for 'bomin'. Use '-' to read from stdin</dd> 
<dt><b>bomout</b></dt> 
<dd>sbom output file. Use '-' to write to stdout</dd>
</dl>
<p><b>Named Arguments</b></p>
 <dl> 
<dt><b>-t<b>,</b><b> --sbom-type</b></b></dt> 
<dd>SBOM type to process (default: auto-detect), required when reading from stdin <p>Possible choices: cdx, spdx</p> </dd> 
<dt><b>--compress='gzip'</b></dt> 
<dd>compress merged tarballs (default: gzip) <p>Possible choices: no, bzip2, gzip, xz, zstd, lz4</p> </dd> 
<dt><b>--apply-patches=False</b></dt> 
<dd>apply debian patches</dd> 
<dt><b>--mtime</b></dt> 
<dd>set mtime for creating tar archives in ISO 8601 format. If this option is not set, the timestamp from the most recent changelog entry is used for reproducible builds.</dd> 
<dt><b>--dldir='downloads'</b></dt> 
<dd>download directory from 'download'</dd> 
<dt><b>--outdir='packed'</b></dt> 
<dd>directory to repack into (default: 'packed')</dd> 
<dt><b>--format='standard-bom-package'</b></dt> 
<dd>Possible choices: standard-bom, standard-bom-package</dd> 
<dt><b>--copy=False</b></dt> 
<dd>copy artifacts into deploy tree instead of symlinking</dd> 
<dt><b>--validate=False</b></dt> 
<dd>validate generated SBOM (only for SPDX)</dd> 
<dt><b>--sources=False</b></dt> 
<dd>operate only on source packages (skip binaries)</dd> 
<dt><b>--binaries=False</b></dt> 
<dd>operate only on binary packages (skip sources)</dd>
</dl><h2>SEE ALSO</h2>
<p><b>debsbom-generate(1)</b>, <b>debsbom-download(1)</b></p> <h2>DEBSBOM</h2>
<p>Part of the <b>debsbom(1)</b> suite.</p> <h2>Author</h2>
<p>Christoph Steiger, Felix Moessbauer</p> <h2>Copyright</h2>
<p>2025, Siemens</p>
