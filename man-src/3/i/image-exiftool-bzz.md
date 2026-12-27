---
title: "Image::ExifTool::BZZ(3)"
name: "image-exiftool-bzz"
section: "3"
letter: "i"
url: "/docs/linux/man/3-image-exiftool-bzz/"
description: "Image::ExifTool::BZZ – Utility to decode BZZ compressed data"
---

<p>Image::ExifTool::BZZ – Utility to decode BZZ compressed data</p> <h2>SYNOPSIS</h2>
<pre><code>This module is used by Image::ExifTool</code></pre><h2>DESCRIPTION</h2>
<p>This module contains definitions required by Image::ExifTool to decode BZZ compressed data in DjVu images.</p> <h2>NOTES</h2>
<p>This code is based on ZPCodec and BSByteStream of DjVuLibre 3.5.21 (see additional copyrights and the first reference below), which are covered under the GNU GPL license.</p>
<p>This is implemented as Image::ExifTool::BZZ instead of Compress::BZZ because I am hoping that someone else will write a proper Compress::BZZ module (with compression ability).</p> <h2>AUTHOR</h2>
<p>Copyright 2003-2026, Phil Harvey (philharvey66 at gmail.com) Copyright 2002, Leon Bottou and Yann Le Cun Copyright 2001, AT&amp;T Copyright 1999-2001, LizardTech Inc.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>REFERENCES</h2>
<dl> 
<dt>&lt;http://djvu.sourceforge.net/&gt;</dt> 
 
<dt>&lt;http://www.djvu.org/&gt;</dt> 

</dl> <h2>SEE ALSO</h2>
<p><b>Image::ExifTool::DjVu</b>(3pm), <b>Image::ExifTool</b>(3pm)</p>
