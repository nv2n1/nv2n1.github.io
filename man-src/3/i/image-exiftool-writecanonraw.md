---
title: "Image::ExifTool::WriteCanonRaw(3)"
name: "image-exiftool-writecanonraw"
section: "3"
letter: "i"
url: "/docs/linux/man/3-image-exiftool-writecanonraw/"
description: "Image::ExifTool::WriteCanonRaw.pl – Write Canon RAW (CRW and CR2) information"
---

<p>Image::ExifTool::WriteCanonRaw.pl – Write Canon RAW (CRW and CR2) information</p> <h2>SYNOPSIS</h2>
<pre><code>These routines are autoloaded by Image::ExifTool::CanonRaw.</code></pre><h2>DESCRIPTION</h2>
<p>This file contains routines used by ExifTool to write Canon CRW and CR2 files and metadata.</p> <h2>NOTES</h2>
<p>The CRW format is a pleasure to work with. All pointer offsets are relative to the start of the data for each directory. If EXIF/TIFF had implemented pointers in this way, it would be MUCH easier to read and write TIFF and JPEG files, and would lead to far fewer problems with corrupted metadata.</p> <h2>AUTHOR</h2>
<p>Copyright 2003-2026, Phil Harvey (philharvey66 at gmail.com)</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p><b>Image::ExifTool::CanonRaw</b>(3pm), <b>Image::ExifTool</b>(3pm), &lt;https://exiftool.org/canon_raw.html&gt;</p>
