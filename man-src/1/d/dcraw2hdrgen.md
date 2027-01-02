---
title: "dcraw2hdrgen(1)"
name: "dcraw2hdrgen"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dcraw2hdrgen/"
description: "dcraw2hdrgen – Parse information in given Digital Camera RAW files and output a hdrgen script for generation of HDR images."
---

<p>dcraw2hdrgen – Parse information in given Digital Camera RAW files and output a hdrgen script for generation of HDR images.</p>
 <h2>SYNOPSIS</h2>
<pre><code>dcraw2hdrgen &lt;file1.cr2&gt; [&lt;file2.cr2&gt;...]</code></pre><h2>DESCRIPTION</h2>
<p>This program can be used to automatically create an hdrgen script for use with software creating HDR images. The exposure information is extracted from RAW files using the `dcraw` tool.</p>
<p>If this script doesn't recognise the exposure settings from the images taken by your camera, please verify if dcraw supports your camera: `dcraw -i -v your_image.cr2`. You should see a detailed information on shot settings including exposure time. Maybe compiling the newest version will help.</p>
 <h2>EXAMPLES</h2>
<dl> 
<dt>dcraw2hdrgen IMG_0001.CR2 IMG_0002.CR2 IMG_0003.CR2 &gt; sample.hdrgen</dt> 
<dd> <p>Creates a sample.hdrgen script for given images.</p>  </dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-dcraw/">dcraw</a></b>(1) <b>pfsindcraw</b>(1) <b>pfsinhdrgen</b>(1) <b>pfshdrcalibrate</b>(1)</p> <h2>BUGS</h2>
<p>Please report bugs and comments on implementation to Grzegorz Krawczyk &lt;gkrawczyk@users.sourceforge.net&gt;.</p>
