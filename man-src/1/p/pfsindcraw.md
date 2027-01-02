---
title: "pfsindcraw(1)"
name: "pfsindcraw"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pfsindcraw/"
description: "pfsindcraw – Read an image in a camera RAW file format supported by DCRAW or LIBRAW and write pfs stream to the standard output"
---

<p>pfsindcraw – Read an image in a camera RAW file format supported by DCRAW or LIBRAW and write pfs stream to the standard output</p> <h2>SYNOPSIS</h2>
<pre><code>pfsindcraw [--native] &lt;file&gt; [&lt;file&gt;...]</code></pre><h2>DESCRIPTION</h2>
<p>This command can be used to read images in a camera RAW file format supported by DCRAW or LIBRAW and write pfs stream to the standard output as if read from 16bit ppm file (no gamma correction, white balance from camera if available). In principle such data should conform to the definition of High Dynamic Range contents used in the pfstools package.</p>
<p>A raw image may in some cases require clamping to remove zero values, see examples.</p> <h2>OPTIONS</h2>
<dl> 
<dt>--<b>native</b>, -<b>n</b></dt> 
<dd>Read images in native camera color space (instead of sRGB). To be used with pfscolortransform. Must be specified before any file name. --<b>dcraw</b>, -<b>d</b> Read images using the original dcraw tool even if libraw is available.</dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt>pfsindcraw img_0070.cr2 | pfsview</dt> 
<dd>View a full dynamic range of a raw image from Canon 350D camera.</dd> 
<dt>pfsindcraw img_0070.cr2 | pfsclamp --rgb | pfstmo_drago03 | pfsout img.jpg</dt> 
<dd>Tone map a raw image and save it as JPEG. Clamping is used to remove zero values, which otherwise result in NaN values after tone mapping.</dd> 
<dt>pfsindcraw --native img_0070.cr2 | pfscolortransform --rgbxyz canon500d.txt | pfsout img.exr</dt> 
<dd>Load a RAW image in its native camera color space, calibrate using matrix stored in canon500d.txt file (not supplied) and save as an EXR image.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>pfsout</b>(1) <b>pfsinppm</b>(1) <b>pfscolortransform</b>(1)</p> <h2>BUGS</h2>
<p>Please report bugs and comments to the pfstools discussion group (http://groups.google.com/group/pfstools).</p>
