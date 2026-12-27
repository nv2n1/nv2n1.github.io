---
title: "Image::ExifTool::Fixup(3)"
name: "image-exiftool-fixup"
section: "3"
letter: "i"
url: "/docs/linux/man/3-image-exiftool-fixup/"
description: "Image::ExifTool::Fixup – Utility to handle pointer fixups"
---

<p>Image::ExifTool::Fixup – Utility to handle pointer fixups</p> <h2>SYNOPSIS</h2>
<pre><code>    use Image::ExifTool::Fixup;
    $fixup = Image::ExifTool::Fixup-&gt;new;
    # add a new fixup to a pointer at the specified offset in data
    $fixup-&gt;AddFixup($offset);
    # add a new Fixup object to the tree
    $fixup-&gt;AddFixup($subFixup);
    $fixup-&gt;{Start} += $shift1;   # shift pointer offsets and values
    $fixup-&gt;{Shift} += $shift2;   # shift pointer values only
    # recursively apply fixups to the specified data
    $fixup-&gt;ApplyFixups(\$data);
    $fixup-&gt;Dump();               # dump debugging information
    $fixup-&gt;IsEmpty();            # return true if no offsets to fix</code></pre><h2>DESCRIPTION</h2>
<p>This module contains the code to keep track of pointers in memory and to shift these pointers as required. It is used by ExifTool to maintain the pointers in image file directories (IFD's).</p> <h2>NOTES</h2>
<p>Keeps track of pointers with different byte ordering, and relies on <b>Image::ExifTool::GetByteOrder()</b> to determine the current byte ordering when adding new pointers to a fixup.</p>
<p>Maintains a hierarchical list of fixups so that the whole hierarchy can be shifted by a simple shift at the base. Hierarchy is collapsed to a linear list when <b>ApplyFixups()</b> is called.</p> <h2>AUTHOR</h2>
<p>Copyright 2003-2026, Phil Harvey (philharvey66 at gmail.com)</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p><b>Image::ExifTool</b>(3pm)</p>
