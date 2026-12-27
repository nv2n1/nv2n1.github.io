---
title: "Image::ExifTool::WritePDF(3)"
name: "image-exiftool-writepdf"
section: "3"
letter: "i"
url: "/docs/linux/man/3-image-exiftool-writepdf/"
description: "Image::ExifTool::WritePDF.pl – Write PDF meta information"
---

<p>Image::ExifTool::WritePDF.pl – Write PDF meta information</p> <h2>SYNOPSIS</h2>
<pre><code>These routines are autoloaded by Image::ExifTool::PDF.</code></pre><h2>DESCRIPTION</h2>
<p>This file contains routines to write PDF metadata.</p> <h2>NOTES</h2>
<p>When writing a PDF, exiftool does not modify the existing data. Instead, the PDF file is appended with an incremental update which can easily be removed to revert the file (by using ExifTool to delete the special &quot;PDF-update&quot; pseudo group).</p> <h2>AUTHOR</h2>
<p>Copyright 2003-2026, Phil Harvey (philharvey66 at gmail.com)</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>REFERENCES</h2>
<dl> 
<dt>&lt;http://partners.adobe.com/public/developer/pdf/index_reference.html&gt;</dt> 

</dl> <h2>SEE ALSO</h2>
<p><b>Image::ExifTool::PDF</b>(3pm), <b>Image::ExifTool</b>(3pm)</p>
