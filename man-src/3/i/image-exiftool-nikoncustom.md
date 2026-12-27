---
title: "Image::ExifTool::NikonCustom(3)"
name: "image-exiftool-nikoncustom"
section: "3"
letter: "i"
url: "/docs/linux/man/3-image-exiftool-nikoncustom/"
description: "Image::ExifTool::NikonCustom – Read and Write Nikon custom settings"
---

<p>Image::ExifTool::NikonCustom – Read and Write Nikon custom settings</p> <h2>SYNOPSIS</h2>
<pre><code>This module is loaded automatically by Image::ExifTool when required.</code></pre><h2>DESCRIPTION</h2>
<p>The Nikon custom functions are very specific to the camera model (and sometimes even change with firmware version). The information is stored as unformatted binary data in the ShotInfo record of the Nikon MakerNotes. This module contains the definitions necessary for Image::ExifTool to decode this information.</p> <h2>AUTHOR</h2>
<p>Copyright 2003-2026, Phil Harvey (philharvey66 at gmail.com)</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>ACKNOWLEDGEMENTS</h2>
<p>Thanks to Jens Duttke and Warren Hatch for their help decoding the D300, D3 and Z9 custom settings. And thanks to the customer service personnel at Best Buy for not bugging me while I spent lots of time playing with their cameras.</p> <h2>SEE ALSO</h2>
<p>&quot;Nikon Tags&quot; in Image::ExifTool::TagNames, <b>Image::ExifTool</b>(3pm)</p>
