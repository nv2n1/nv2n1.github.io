---
title: "Image::ExifTool::Real(3)"
name: "image-exiftool-real"
section: "3"
letter: "i"
url: "/docs/linux/man/3-image-exiftool-real/"
description: "Image::ExifTool::Real – Read Real audio/video meta information"
---

<p>Image::ExifTool::Real – Read Real audio/video meta information</p> <h2>SYNOPSIS</h2>
<pre><code>This module is used by Image::ExifTool</code></pre><h2>DESCRIPTION</h2>
<p>This module contains the routines required by Image::ExifTool to read meta information in RealAudio (RA), RealMedia (RM, RV and RMVB) and RealMedia Metafile (RAM and RPM) files.</p> <h2>NOTES</h2>
<p>There must be a bug in the software that wrote the Metadata used in the test file t/images/Real.rm because the TrackLyricsDataSize word is written little-endian, but the Real format is big-endian.</p> <h2>AUTHOR</h2>
<p>Copyright 2003-2026, Phil Harvey (philharvey66 at gmail.com)</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>REFERENCES</h2>
<dl> 
<dt>&lt;http://www.getid3.org/&gt;</dt> 
 
<dt>&lt;https://common.helixcommunity.org/nonav/2003/HCS_SDK_r5/htmfiles/rmff.htm&gt;</dt> 

</dl> <h2>SEE ALSO</h2>
<p>&quot;Real Tags&quot; in Image::ExifTool::TagNames, <b>Image::ExifTool</b>(3pm)</p>
