---
title: "Image::ExifTool::WritePostScript(3)"
name: "image-exiftool-writepostscript"
section: "3"
letter: "i"
url: "/docs/linux/man/3-image-exiftool-writepostscript/"
description: "Image::ExifTool::WritePostScript.pl – Write PostScript meta information"
---

<p>Image::ExifTool::WritePostScript.pl – Write PostScript meta information</p> <h2>SYNOPSIS</h2>
<pre><code>This file is autoloaded by Image::ExifTool::PostScript.</code></pre><h2>DESCRIPTION</h2>
<p>This file contains routines to write meta information in PostScript documents. Six forms of meta information may be written:</p>

<pre>    1) PostScript comments (Adobe DSC specification)
    2) XMP information embedded in a document-level XMP stream
    3) EXIF information embedded in a Photoshop record
    4) IPTC information embedded in a PhotoShop record
    5) ICC_Profile information embedded in an ICCProfile record
    6) TIFF information embedded in DOS-style binary header
</pre> <h2>NOTES</h2>
<p>Currently, information is written only in the outer-level document.</p>
<p>Photoshop will discard meta information in a PostScript document if it has to rasterize the image, and it will rasterize anything that doesn't contain the Photoshop-specific 'ImageData' tag. So don't expect Photoshop to read any meta information added to EPS images that it didn't create.</p>
<p>The following two acronyms may be confusing since they are so similar and have different meanings with respect to PostScript documents:</p>

<pre>    DSC = Document Structuring Conventions
    DCS = Desktop Color Separation
</pre> <h2>REFERENCES</h2>
<p>See references in PostScript.pm, plus:</p>
<dl> 
<dt>&lt;http://www.adobe.com/products/postscript/pdfs/PLRM.pdf&gt;</dt> 
 
<dt>&lt;http://www-cdf.fnal.gov/offline/PostScript/PLRM2.pdf&gt;</dt> 
 
<dt>&lt;http://partners.adobe.com/public/developer/en/acrobat/sdk/pdf/pdf_creation_apis_and_specs/pdfmarkReference.pdf&gt;</dt> 

</dl> <h2>ACKNOWLEDGEMENTS</h2>
<p>Thanks to Tim Kordick for his help testing the EPS writer.</p> <h2>AUTHOR</h2>
<p>Copyright 2003-2026, Phil Harvey (philharvey66 at gmail.com)</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p><b>Image::ExifTool::PostScript</b>(3pm), <b>Image::ExifTool</b>(3pm)</p>
