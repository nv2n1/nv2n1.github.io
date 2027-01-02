---
title: "pfsflip(1)"
name: "pfsflip"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pfsflip/"
description: "pfsflip – Flip images horizontally and/or vertically."
---

<p>pfsflip – Flip images horizontally and/or vertically.</p> <h2>SYNOPSIS</h2>
<pre><code>pfsflip [--h] [--v] [--help]</code></pre><h2>DESCRIPTION</h2>
<p>Use this command to flip images from a stream of pfs. The --h option results in a horizontal exchange, and the --v option results in a vertical exchange. Both options may be applied, which is equivalent to rotation of the image 180 degrees.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt>--h, -h</dt> 
<dd> <p>Flip the image horizontally.</p>  </dd> 
<dt>--v, -v</dt> 
<dd> <p>Flip the image vertically.</p>  </dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt>pfsin memorial.hdr | pfsflip -h -v | pfsout memorial_gc.hdr</dt> 
<dd> <p>Flip memorial image horizontally and vertically (rotate the image 180 degrees) and save to memorial_gc.hdr.</p>  </dd>
</dl> <h2>NOTES</h2>
<p>Notice that either --h or --v must be specified.</p>
 <h2>SEE ALSO</h2>
<p><b>pfsin(1)</b> <b>pfsout(1)</b> <b>pfsrotate(1)</b></p>
 <h2>BUGS</h2>
<p>Please report bugs and comments to Alexander Efremov &lt;aefremov@mpi-sb.mpg.de&gt;.</p>
