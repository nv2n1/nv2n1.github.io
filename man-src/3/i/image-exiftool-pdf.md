---
title: "Image::ExifTool::PDF(3)"
name: "image-exiftool-pdf"
section: "3"
letter: "i"
url: "/docs/linux/man/3-image-exiftool-pdf/"
description: "Image::ExifTool::PDF – Read PDF meta information"
---

<p>Image::ExifTool::PDF – Read PDF meta information</p> <h2>SYNOPSIS</h2>
<pre><code>This module is loaded automatically by Image::ExifTool when required.</code></pre><h2>DESCRIPTION</h2>
<p>This code reads meta information from PDF (Adobe Portable Document Format) files. It supports object streams introduced in PDF-1.5 but only with a limited set of Filter and Predictor algorithms, however all standard encryption methods through PDF-2.0 are supported, including AESV2 (AES-128) and AESV3 (AES-256).</p> <h2>AUTHOR</h2>
<p>Copyright 2003-2026, Phil Harvey (philharvey66 at gmail.com)</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>REFERENCES</h2>
<dl> 
<dt>&lt;http://partners.adobe.com/public/developer/pdf/index_reference.html&gt;</dt> 
 
<dt>Crypt::RC4</dt> 
 
<dt>&lt;http://www.adobe.com/devnet/acrobat/pdfs/PDF32000_2008.pdf&gt;</dt> 
 
<dt>&lt;http://www.adobe.com/content/dam/Adobe/en/devnet/pdf/pdfs/adobe_supplement_iso32000.pdf&gt;</dt> 
 
<dt>&lt;http://tools.ietf.org/search/rfc3454&gt;</dt> 
 
<dt>&lt;http://www.armware.dk/RFC/rfc/rfc4013.html&gt;</dt> 

</dl> <h2>SEE ALSO</h2>
<p>&quot;PDF Tags&quot; in Image::ExifTool::TagNames, <b>Image::ExifTool</b>(3pm)</p>
