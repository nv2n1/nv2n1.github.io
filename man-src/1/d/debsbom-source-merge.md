---
title: "debsbom-source-merge(1)"
name: "debsbom-source-merge"
section: "1"
letter: "d"
url: "/docs/linux/man/1-debsbom-source-merge/"
description: "debsbom-source-merge – debsbom source-merge command"
---

<p>debsbom-source-merge – debsbom source-merge command</p> <h2>SYNOPSIS</h2>
<pre><code>debsbom source-merge [-h] [-t {cdx,spdx}]
                     [--compress {no,bzip2,gzip,xz,zstd,lz4}]
                     [--apply-patches] [--mtime MTIME] [--pkgdir PKGDIR]
                     [--outdir OUTDIR]
                     [bomin]</code></pre><h2>DESCRIPTION</h2>
<p>Merge referenced source packages</p>
<p>Processes an SBOM and merges the .orig and .debian tarballs. The tarballs have to be downloaded first.</p> <h2>OPTIONS</h2>
<p><b>Positional Arguments</b></p>
 <dl> 
<dt><b>bomin</b></dt> 
<dd>sbom file(s) to process for 'bomin'. Use '-' to read from stdin</dd>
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
<dt><b>--pkgdir='downloads/sources'</b></dt> 
<dd>directory with downloaded packages</dd> 
<dt><b>--outdir='downloads/sources'</b></dt> 
<dd>directory to store the merged files</dd>
</dl><h2>SEE ALSO</h2>
<p><b>debsbom-download(1)</b>, <b>debsbom-repack(1)</b></p> <h2>DEBSBOM</h2>
<p>Part of the <b>debsbom(1)</b> suite.</p> <h2>Author</h2>
<p>Christoph Steiger, Felix Moessbauer</p> <h2>Copyright</h2>
<p>2025, Siemens</p>
