---
title: "PS_open_image_file(3)"
name: "ps_open_image_file"
section: "3"
letter: "p"
url: "/docs/linux/man/3-ps_open_image_file/"
description: "PS_open_image_file – Opens an image from file"
---

<p>PS_open_image_file – Opens an image from file</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;pslib.h&gt;
int PS_open_image_file(PSDoc *psdoc, const char *type, const char *filename, const char *stringparam, int intparam)</code></pre><h2>DESCRIPTION</h2>
<p>This function reads image data from a file. It can read png, jpeg, gif, tiff, and eps files. png, jpeg, gif, and tiff images can only be read if pslib has been compiled with support for those formats. Once an image has been loaded it can be placed on a page with <b>PS_place_image(3)</b>.</p>
<p>Since version 0.4.5 of pslib images are read by default for later reuse. This means that the image is saved into a so called reusable stream object. Later calls of <b>PS_place_image(3)</b> 			will only put a short sequence of postscript code into the output file replaying the image. This reduces the overall postscript file size, speeds up its processing by the postscript rip and allows to place images into templates. This behaviour can be turned off by setting the parameter `imagereuse' to false with <b>PS_set_parameter(3)</b>.</p> <h2>RETURN VALUE</h2>
<p>Returns identifier of image or zero in case of an error. The identifier is a positiv number greater 0.</p> <h2>SEE ALSO</h2>
<p>PS_open_image(3), PS_place_image(3), PS_close_image(3)</p> <h2>AUTHOR</h2>
<p>This manual page was written by Uwe Steinmann uwe@steinmann.cx.</p>
