---
title: "analyze-dmk(1)"
name: "analyze-dmk"
section: "1"
letter: "a"
url: "/docs/linux/man/1-analyze-dmk/"
description: "empty-dmk, dsk2dmk, svi2dmk, svicpm2dmk, der2dmk, combine-dmk, analyze-dmk – Tools for handling DMK disk image files"
---

<p>empty-dmk, dsk2dmk, svi2dmk, svicpm2dmk, der2dmk, combine-dmk, analyze-dmk – Tools for handling DMK disk image files</p> <h2>SYNOPSIS</h2>
<pre><code>empty-dmk file.dmk
dsk2dmk file.dsk file.dmk
svi2dmk file.dsk file.dmk
svicpm2dmk file.dsk file.dmk
der2dmk file.dsk file.der file.dmk
combine-dmk
analyze-dmk file.dmk</code></pre><h2>DESCRIPTION</h2>
<p>These tools are used to handle DMK disk images. Those images can represent strangely formatted disks and are used by <i>openmsx</i>(1) to allow correct emulation of disks which use those features for copy protection.</p>
<p>All tools except <i>combine-dmk</i> have a <i>--help</i> argument which explains their usage.</p>
<p><b>empty-dmk</b> creates a new empty DMK image file.</p>
<p><b>dsk2dmk</b> creates a new DMK image file and initializes it with the contents of a DSK image file.</p>
<p><b>svi2dmk</b> creates a new DMK image file and initializes it with the contents of a special image file. See <i>svi2dmk --help</i> for more information.</p>
<p><b>svicpm2dmk</b> creates a new DMK image file and initializes it with the contents of a special image file (CP/M version). See <i>svicpm2dmk --help</i> for more information.</p>
<p><b>der2dmk</b> creates a new DMK image file and initializes it with the contents of a DSK image file. In addition, the error state from a DER disk error file is used to initialize the disk's error state.</p>
<p><b>combine-dmk</b> reads a series of files named <i>DMK-tt-h.DAT</i> where <i>tt</i> is the track number, and <i>h</i> is the head, and creates a DMK image file named <i>out.dmk</i>, which is initialized with the data from those files.</p>
<p><b>analyze-dmk</b> reads a DMK image file and prints statistics about it to the standard output.</p>
 <h2>SEE ALSO</h2>
<p><b>openmsx</b>(1)</p>
