---
title: "Image::ExifTool::Shortcuts(3)"
name: "image-exiftool-shortcuts"
section: "3"
letter: "i"
url: "/docs/linux/man/3-image-exiftool-shortcuts/"
description: "Image::ExifTool::Shortcuts – ExifTool shortcut tags"
---

<p>Image::ExifTool::Shortcuts – ExifTool shortcut tags</p> <h2>SYNOPSIS</h2>
<pre><code>This module is required by Image::ExifTool.</code></pre><h2>DESCRIPTION</h2>
<p>This module contains definitions for tag name shortcuts used by Image::ExifTool. You can customize this file to add your own shortcuts.</p>
<p>Individual users may also add their own shortcuts to the .ExifTool_config file in their home directory (or the directory specified by the EXIFTOOL_HOME environment variable). The shortcuts are defined in a hash called %Image::ExifTool::UserDefined::Shortcuts. The keys of the hash are the shortcut names, and the elements are either tag names or references to lists of tag names.</p>
<p>An example shortcut definition in .ExifTool_config:</p>

<pre>    %Image::ExifTool::UserDefined::Shortcuts = (
        MyShortcut =&gt; ['createdate','exif:exposuretime','aperture'],
        MyAlias =&gt; 'FocalLengthIn35mmFormat',
    );
</pre>
<p>In this example, MyShortcut is a shortcut for the CreateDate, EXIF:ExposureTime and Aperture tags, and MyAlias is a shortcut for FocalLengthIn35mmFormat.</p>
<p>The target tag names may contain an optional group name prefix. A group name applied to the shortcut will be ignored for any target tag with a group name prefix.</p> <h2>AUTHOR</h2>
<p>Copyright 2003-2026, Phil Harvey (philharvey66 at gmail.com)</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p><b>Image::ExifTool</b>(3pm)</p>
