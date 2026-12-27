---
title: "Image::ExifTool::AFCP(3)"
name: "image-exiftool-afcp"
section: "3"
letter: "i"
url: "/docs/linux/man/3-image-exiftool-afcp/"
description: "Image::ExifTool::AFCP – Read/write AFCP trailer"
---

<p>Image::ExifTool::AFCP – Read/write AFCP trailer</p> <h2>SYNOPSIS</h2>
<pre><code>This module is used by Image::ExifTool</code></pre><h2>DESCRIPTION</h2>
<p>This module contains definitions required by Image::ExifTool to extract information from the AFCP trailer. Although the AFCP specification is compatible with various file formats, ExifTool currently only processes AFCP in JPEG images.</p> <h2>NOTES</h2>
<p>AFCP is a specification which allows meta information (including IPTC) to be appended to the end of a file.</p>
<p>It is a poorly designed protocol because (like TIFF) it uses absolute offsets to specify data locations. This is a huge blunder because it makes the AFCP information dependent on the file length, so it is easily invalidated by image editing software which doesn't recognize the AFCP trailer to fix up these offsets when the file length changes. ExifTool will attempt to fix these invalid offsets if possible.</p>
<p>Scanning for AFCP information may be time consuming, especially when reading from a sequential device, since the information is at the end of the file. In these instances, the ExifTool FastScan option may be used to disable scanning for AFCP information.</p> <h2>AUTHOR</h2>
<p>Copyright 2003-2026, Phil Harvey (philharvey66 at gmail.com)</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>REFERENCES</h2>
<dl> 
<dt>&lt;http://www.tocarte.com/media/axs_afcp_spec.pdf&gt;</dt> 

</dl> <h2>SEE ALSO</h2>
<p>&quot;AFCP Tags&quot; in Image::ExifTool::TagNames, <b>Image::ExifTool</b>(3pm)</p>
