---
title: "Image::ExifTool::WritePNG(3)"
name: "image-exiftool-writepng"
section: "3"
letter: "i"
url: "/docs/linux/man/3-image-exiftool-writepng/"
description: "Image::ExifTool::WritePNG.pl – Write PNG meta information"
---

<p>Image::ExifTool::WritePNG.pl – Write PNG meta information</p> <h2>SYNOPSIS</h2>
<pre><code>These routines are autoloaded by Image::ExifTool::PNG.</code></pre><h2>DESCRIPTION</h2>
<p>This file contains routines to write PNG metadata.</p> <h2>NOTES</h2>
<p>Compress::Zlib is required to write compressed text.</p>
<p>Existing text tags are always rewritten in their original form (compressed zTXt, uncompressed tEXt or international iTXt), so pre-existing compressed information can only be modified if Compress::Zlib is available.</p>
<p>Newly created textual information is written in uncompressed tEXt form by default, or as compressed zTXt if the Compress option is used and Compress::Zlib is available (but only if the resulting compressed data is smaller than the original text, which isn't always the case for short text strings).</p> <h2>AUTHOR</h2>
<p>Copyright 2003-2026, Phil Harvey (philharvey66 at gmail.com)</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p><b>Image::ExifTool::PNG</b>(3pm), <b>Image::ExifTool</b>(3pm)</p>
