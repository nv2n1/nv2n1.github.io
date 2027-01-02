---
title: "PS_place_image(3)"
name: "ps_place_image"
section: "3"
letter: "p"
url: "/docs/linux/man/3-ps_place_image/"
description: "PS_place_image – Places image on the page"
---

<p>PS_place_image – Places image on the page</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;pslib.h&gt;
void PS_place_image(PSDoc *psdoc, int imageid, float x, float y, float scale)</code></pre><h2>DESCRIPTION</h2>
<p>Places a formerly loaded image at the current point on the page. The image is scaled if <b>x</b> and <b>y</b> have values unequal to 1.</p>
<p>The image data is ascii85 encoding which is only 20 percent larger than the raw binary data of the image (The binary data is not equal to the file size but somewhat smaller, because the file also contains an image header.). You can turn on hex encoding by setting the parameter `imageencoding' to `hex'. Hex encoding doubles the size of the image data.</p>

<p>Since version 0.4.5 of pslib images are fully read and saved into the output postscript file when they are opened with <b>PS_open_image(3)</b> or <b>PS_open_image_file(3)</b>. Later calls of <b>PS_place_image(3)</b> just replay the image. This behaviour can be turned off by setting the parameter `imagereuse' to false with <b>PS_set_parameter(3)</b>.</p>
<p>If image reuse is not turned of, this function may be called within a template.</p> <h2>SEE ALSO</h2>
<p>PS_open_image(3), PS_open_image_file(3)</p> <h2>AUTHOR</h2>
<p>This manual page was written by Uwe Steinmann uwe@steinmann.cx.</p>
