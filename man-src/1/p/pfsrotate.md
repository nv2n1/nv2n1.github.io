---
title: "pfsrotate(1)"
name: "pfsrotate"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pfsrotate/"
description: "pfsrotate – Rotate images 90 degrees."
---

<p>pfsrotate – Rotate images 90 degrees.</p> <h2>SYNOPSIS</h2>
<pre><code>pfsrotate [--r] [--help]</code></pre><h2>DESCRIPTION</h2>
<p>Use this command to rotate images from a stream of pfs. This command is useful for output on hardcopy devices with aspect ratios opposite to the input image. By default, the image is rotated clockwise. The --r option may be used to rotate the image counter-clockwise instead.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt>--r, -r</dt> 
<dd> <p>Rotate the image counter-clockwise instead of clockwise.</p>  </dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt>pfsin memorial.hdr | pfsrotate -r | pfsout memorial_gc.hdr</dt> 
<dd> <p>Rotate memorial image 90 degrees counter-clockwise and save to memorial_gc.hdr.</p>  </dd>
</dl> <h2>NOTES</h2>
<p>To rotate an image 180 degrees, use <b>pfsflip</b>(1) with both the --h and --v options specified.</p>
 <h2>SEE ALSO</h2>
<p><b>pfsin(1)</b> <b>pfsout(1)</b> <b>pfsflip(1)</b></p>
 <h2>BUGS</h2>
<p>Please report bugs and comments to Alexander Efremov &lt;aefremov@mpi-sb.mpg.de&gt;.</p>
