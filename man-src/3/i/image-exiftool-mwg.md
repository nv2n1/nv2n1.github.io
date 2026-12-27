---
title: "Image::ExifTool::MWG(3)"
name: "image-exiftool-mwg"
section: "3"
letter: "i"
url: "/docs/linux/man/3-image-exiftool-mwg/"
description: "Image::ExifTool::MWG – Metadata Working Group support"
---

<p>Image::ExifTool::MWG – Metadata Working Group support</p> <h2>SYNOPSIS</h2>
<pre><code>    # enable MWG Composite tags
    use Image::ExifTool::MWG;
    Image::ExifTool::MWG::Load();
    # enable MWG strict mode
    $Image::ExifTool::MWG::strict = 1;
    # disable MWG strict mode
    $Image::ExifTool::MWG::strict = 0;</code></pre><h2>DESCRIPTION</h2>
<p>The MWG module contains Composite tag definitions which are designed to simplify implementation of the Metadata Working Group guidelines. These special MWG Composite tags are enabled by calling the <b>Load()</b> method:</p>

<pre>    use Image::ExifTool::MWG;
    Image::ExifTool::MWG::Load();
</pre>
<p>By default, loading the MWG Composite tags enables &quot;strict MWG conformance&quot; unless previously enabled or disabled by the user. In this mode, ExifTool will generate a Warning instead of extracting EXIF, IPTC and XMP from non-standard locations. The strict mode may be disabled or enabled at any time by setting the MWG &quot;strict&quot; flag to 0 or 1. eg)</p>

<pre>    $Image::ExifTool::MWG::strict = 0;
</pre>
<p>This module also contains the MWG XMP tags which are loaded automatically by ExifTool as required, and are independent of the MWG Composite tags which must be loaded explicitly as described above.</p> <h2>AUTHOR</h2>
<p>Copyright 2003-2026, Phil Harvey (philharvey66 at gmail.com)</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>REFERENCES</h2>
<dl> 
<dt>&lt;http://www.metadataworkinggroup.org/&gt;</dt> 

</dl> <h2>SEE ALSO</h2>
<p>&quot;MWG Tags&quot; in Image::ExifTool::TagNames, <b>Image::ExifTool</b>(3pm)</p>
