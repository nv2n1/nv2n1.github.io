---
title: "Image::ExifTool::CanonRaw(3)"
name: "image-exiftool-canonraw"
section: "3"
letter: "i"
url: "/docs/linux/man/3-image-exiftool-canonraw/"
description: "Image::ExifTool::CanonRaw – Read Canon RAW (CRW) meta information"
---

<p>Image::ExifTool::CanonRaw – Read Canon RAW (CRW) meta information</p> <h2>SYNOPSIS</h2>
<pre><code>This module is loaded automatically by Image::ExifTool when required.</code></pre><h2>DESCRIPTION</h2>
<p>This module contains definitions required by Image::ExifTool to interpret meta information from Canon CRW raw files. These files are written directly by some Canon cameras, and contain meta information similar to that found in the EXIF Canon maker notes.</p> <h2>NOTES</h2>
<p>The CR2 format written by some Canon cameras is very different the CRW format processed by this module. (CR2 is TIFF-based and uses standard EXIF tags.)</p> <h2>AUTHOR</h2>
<p>Copyright 2003-2026, Phil Harvey (philharvey66 at gmail.com)</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>REFERENCES</h2>
<dl> 
<dt>&lt;http://www.cybercom.net/~dcoffin/dcraw/&gt;</dt> 
 
<dt>&lt;http://www.wonderland.org/crw/&gt;</dt> 
 
<dt>&lt;http://xyrion.org/ciff/&gt;</dt> 
 
<dt>&lt;https://exiftool.org/canon_raw.html&gt;</dt> 

</dl> <h2>ACKNOWLEDGEMENTS</h2>
<p>Thanks to Dave Nicholson for decoding a number of new tags.</p> <h2>SEE ALSO</h2>
<p>&quot;CanonRaw Tags&quot; in Image::ExifTool::TagNames, <b>Image::ExifTool::Canon</b>(3pm), <b>Image::ExifTool</b>(3pm)</p>
