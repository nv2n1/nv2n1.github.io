---
title: "Image::ExifTool::InDesign(3)"
name: "image-exiftool-indesign"
section: "3"
letter: "i"
url: "/docs/linux/man/3-image-exiftool-indesign/"
description: "Image::ExifTool::InDesign – Read/write meta information in Adobe InDesign files"
---

<p>Image::ExifTool::InDesign – Read/write meta information in Adobe InDesign files</p> <h2>SYNOPSIS</h2>
<pre><code>This module is used by Image::ExifTool</code></pre><h2>DESCRIPTION</h2>
<p>This module contains routines required by Image::ExifTool to read XMP meta information from Adobe InDesign (.IND, .INDD and .INDT) files.</p> <h2>LIMITATIONS</h2>
<p>1) Only XMP meta information is processed.</p>
<p>2) A new XMP stream may not be created, so XMP tags may only be written to InDesign files which previously contained XMP.</p>
<p>3) File sizes of greater than 2 GB are supported only if the system supports them and the LargeFileSupport option is enabled.</p> <h2>AUTHOR</h2>
<p>Copyright 2003-2026, Phil Harvey (philharvey66 at gmail.com)</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>REFERENCES</h2>
<dl> 
<dt>&lt;http://www.adobe.com/devnet/xmp/pdfs/XMPSpecificationPart3.pdf&gt;</dt> 

</dl> <h2>SEE ALSO</h2>
<p><b>Image::ExifTool</b>(3pm)</p>
