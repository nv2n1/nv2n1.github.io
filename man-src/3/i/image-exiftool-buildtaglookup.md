---
title: "Image::ExifTool::BuildTagLookup(3)"
name: "image-exiftool-buildtaglookup"
section: "3"
letter: "i"
url: "/docs/linux/man/3-image-exiftool-buildtaglookup/"
description: "Image::ExifTool::BuildTagLookup – Build ExifTool tag lookup tables"
---

<p>Image::ExifTool::BuildTagLookup – Build ExifTool tag lookup tables</p> <h2>DESCRIPTION</h2>
<p>This module is used to generate the tag lookup tables in Image::ExifTool::TagLookup.pm and tag name documentation in Image::ExifTool::TagNames.pod, as well as HTML tag name documentation. It is used before each new ExifTool release to update the lookup tables and documentation, but it is not used otherwise. It also performs some validation and consistency checks on the tag tables.</p> <h2>SYNOPSIS</h2>
<pre><code>  use Image::ExifTool::BuildTagLookup;
  $builder = Image::ExifTool::BuildTagLookup-&gt;new;
  # update Image::ExifTool::TagLookup
  $ok = $builder-&gt;WriteTagLookup('lib/Image/ExifTool/TagLookup.pm');
  # update the tag name documentation
  $ok = $builder-&gt;WriteTagNames('lib/Image/ExifTool/TagNames.pod','html');
  # print some statistics
  my $count = $$builder{COUNT};
  foreach (sort keys %$count) {
      printf "%5d %s\n", $$count{$_}, $_;
  }</code></pre><h2>MEMBER VARIABLES</h2>
<dl> 
<dt>PRESERVE_DATE</dt> 
<dd>Flag to preserve &quot;Last revised&quot; date in HTML files. Set before calling <b>WriteTagNames()</b>.</dd> 
<dt>COUNT</dt> 
<dd>Reference to hash containing counting statistics. Keys are the descriptions, and values are the numerical counts. Valid after BuildTagLookup object is created, but additional statistics are added by <b>WriteTagNames()</b>.</dd> 
<dt>WRITE_PSEUDO</dt> 
<dd>Returned list of writable pseudo tags.</dd>
</dl> <h2>AUTHOR</h2>
<p>Copyright 2003-2026, Phil Harvey (philharvey66 at gmail.com)</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p><b>Image::ExifTool</b>(3pm), <b>Image::ExifTool::TagLookup</b>(3pm), <b>Image::ExifTool::TagNames</b>(3pm)</p>
