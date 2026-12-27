---
title: "Image::ExifTool::WritePhotoshop(3)"
name: "image-exiftool-writephotoshop"
section: "3"
letter: "i"
url: "/docs/linux/man/3-image-exiftool-writephotoshop/"
description: "Image::ExifTool::WritePhotoshop.pl – Write Photoshop IRB meta information"
---

<p>Image::ExifTool::WritePhotoshop.pl – Write Photoshop IRB meta information</p> <h2>SYNOPSIS</h2>
<pre><code>This file is autoloaded by Image::ExifTool::Photoshop.</code></pre><h2>DESCRIPTION</h2>
<p>This file contains routines to write Photoshop metadata.</p> <h2>NOTES</h2>
<p>Photoshop IRB blocks may have an associated resource name. By default, the existing name is preserved when rewriting a resource, and an empty name is used when creating a new resource. However, a different resource name may be specified by defining a &quot;SetResourceName&quot; entry in the tag information hash. With this defined, a new resource name may be appended to the value in the form &quot;VALUE/#NAME#/&quot; (the slashes and hashes are literal). If &quot;SetResourceName&quot; is anything other than '1', the value is used as a default resource name, and applied if no appended name is provided.</p> <h2>AUTHOR</h2>
<p>Copyright 2003-2026, Phil Harvey (philharvey66 at gmail.com)</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p><b>Image::ExifTool::Photoshop</b>(3pm), <b>Image::ExifTool</b>(3pm)</p>
