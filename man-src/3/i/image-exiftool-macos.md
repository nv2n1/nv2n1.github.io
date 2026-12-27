---
title: "Image::ExifTool::MacOS(3)"
name: "image-exiftool-macos"
section: "3"
letter: "i"
url: "/docs/linux/man/3-image-exiftool-macos/"
description: "Image::ExifTool::MacOS – Read/write MacOS system tags"
---

<p>Image::ExifTool::MacOS – Read/write MacOS system tags</p> <h2>SYNOPSIS</h2>
<pre><code>This module is used by Image::ExifTool</code></pre><h2>DESCRIPTION</h2>
<p>This module contains definitions required by Image::ExifTool to extract MDItem* and XAttr* tags on MacOS systems using the &quot;mdls&quot; and &quot;xattr&quot; utilities respectively. It also reads metadata directly from the MacOS &quot;_.&quot; sidecar files that are used on some filesystems to store file attributes. Writable tags use &quot;xattr&quot;, &quot;setfile&quot; or &quot;osascript&quot; for writing.</p> <h2>AUTHOR</h2>
<p>Copyright 2003-2026, Phil Harvey (philharvey66 at gmail.com)</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p>&quot;MacOS Tags&quot; in Image::ExifTool::TagNames, <b>Image::ExifTool</b>(3pm)</p>
