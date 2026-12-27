---
title: "Image::ExifTool::HtmlDump(3)"
name: "image-exiftool-htmldump"
section: "3"
letter: "i"
url: "/docs/linux/man/3-image-exiftool-htmldump/"
description: "Image::ExifTool::HtmlDump – Dump information in hex to HTML page"
---

<p>Image::ExifTool::HtmlDump – Dump information in hex to HTML page</p> <h2>SYNOPSIS</h2>
<pre><code>    use Image::ExifTool::HtmlDump;
    my $dump = Image::ExifTool::HtmlDump-&gt;new;
    $dump-&gt;Add($start, $size, $comment);
    $dump-&gt;Print($dumpInfo, $raf, $dataPt, $dataPos, $outfile);</code></pre><h2>DESCRIPTION</h2>
<p>This module contains code used to generate an HTML-based hex dump of information for debugging purposes. This is code is called when the ExifTool 'HtmlDump' option is used.</p>
<p>Currently, only EXIF/TIFF and JPEG information is dumped.</p> <h2>BUGS</h2>
<p>Due to a memory allocation bug in ActivePerl 5.8.x for Windows, this code may run extremely slowly when processing large files with this version of Perl.</p>
<p>An HTML 4 compliant browser is needed to properly display the generated HTML page.</p> <h2>AUTHOR</h2>
<p>Copyright 2003-2026, Phil Harvey (philharvey66 at gmail.com)</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p><b>Image::ExifTool</b>(3pm)</p>
