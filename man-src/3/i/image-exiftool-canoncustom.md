---
title: "Image::ExifTool::CanonCustom(3)"
name: "image-exiftool-canoncustom"
section: "3"
letter: "i"
url: "/docs/linux/man/3-image-exiftool-canoncustom/"
description: "Image::ExifTool::CanonCustom – Read and Write Canon custom functions"
---

<p>Image::ExifTool::CanonCustom – Read and Write Canon custom functions</p> <h2>SYNOPSIS</h2>
<pre><code>This module is loaded automatically by Image::ExifTool when required.</code></pre><h2>DESCRIPTION</h2>
<p>The Canon custom functions meta information is very specific to the camera model, and is found in both the EXIF maker notes and in the Canon RAW files. This module contains the definitions necessary for Image::ExifTool to read this information.</p> <h2>AUTHOR</h2>
<p>Copyright 2003-2026, Phil Harvey (philharvey66 at gmail.com)</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>REFERENCES</h2>
<dl> 
<dt>&lt;http://park2.wakwak.com/~tsuruzoh/Computer/Digicams/exif-e.html&gt;</dt> 

</dl> <h2>ACKNOWLEDGEMENTS</h2>
<p>Thanks to Christian Koller for his work in decoding the 20D custom functions, Rainer Honle for decoding the 5D custom functions and David Pitcher for adding a few undocumented 1DmkIII settings.</p> <h2>SEE ALSO</h2>
<p>&quot;Canon Tags&quot; in Image::ExifTool::TagNames, <b>Image::ExifTool</b>(3pm)</p>
