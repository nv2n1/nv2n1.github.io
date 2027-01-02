---
title: "sort-pictures(1)"
name: "sort-pictures"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sort-pictures/"
description: "sort-pictures – sort pictures according to exif date"
---

<p>sort-pictures – sort pictures according to exif date</p> <h2>SYNOPSIS</h2>
<pre><code>sort-pictures</code></pre><h2>DESCRIPTION</h2>
<p>Sort-pictures uses the exif tags in jpeg pictures recovered by recoverjpeg in directories. It creates hard links to organize sorted pictures.</p>
<p>Running sort-pictures will scan the current directory for files named after the template image?????*.jpg (image followed by at least five characters followed by .jpg). A new hardlink will be created for each file in one of the following directories:</p>
<dl> 
<dt>•</dt> 
<dd><i>invalid</i> The picture is an invalid JFIF file.</dd> 
<dt>•</dt> 
<dd><i>small</i> The picture size is less than 100,000 bytes.</dd> 
<dt>•</dt> 
<dd><i>undated</i> Sort-pictures was unable to determine the date of the picture from the exif tags.</dd> 
<dt>•</dt> 
<dd><i>YYYY-MM-DD</i> A directory representing the date at which the picture was taken.</dd>
</dl> <h2>SEE ALSO</h2>
<p>recoverjpeg(1) remove-duplicates(1)</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2004-2016 Samuel Tardieu <a href="mailto:sam@rfc1149.net">sam@rfc1149.net</a>. This is free software; see the source for copying conditions. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p> <h2>AUTHORS</h2>
<p>Samuel Tardieu <a href="mailto:sam@rfc1149.net">sam@rfc1149.net</a>.</p>
