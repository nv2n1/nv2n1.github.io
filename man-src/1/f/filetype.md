---
title: "filetype(1)"
name: "filetype"
section: "1"
letter: "f"
url: "/docs/linux/man/1-filetype/"
description: "filetype – Infer file type and MIME type of any file/buffer."
---

<p>filetype – Infer file type and MIME type of any file/buffer.</p> <h2>DESCRIPTION</h2>
<p>Currently, the following patterns are recognised:</p>
<p>- Image: bmp, cr2, dwg, gif, heic, ico, jpg, jpx, jxr, png, psd, tif, xcf, webp.</p>
<p>- Video: avi, flv, m4v, mkv, mov, mp4, mpg, webm, wmv, 3gpp.</p>
<p>- Audio: aac, aiff, amr, flac, m4a, mid, mp3, ogg, wav.</p>
<p>- Archive: ar, br, bz2, cab, crx, dcm, deb, eot, epub, exe, gz, lz, lzo, lz4, nes, pdf, ps, rar, rpm, rtf, sqlite, swf, tar, xz, zip, Z, 7z.</p>
<p>- Font: otf, ttf, woff, woff2.</p>
<p>- Application: wasm.</p> <h2>SYNOPSIS</h2>
<p>usage: filetype [-h] [-v] file [file ...]</p><p>Determine type of FILEs.</p><h3>positional arguments:</h3><dl> 
 
<dd>file</dd>
</dl><h3>optional arguments:</h3><dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show this help message and exit</dd> 
<dt><b>-v</b>, <b>--version</b></dt> 
<dd>output version information and exit</dd>
</dl>
