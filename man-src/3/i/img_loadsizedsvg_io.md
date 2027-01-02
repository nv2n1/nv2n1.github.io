---
title: "IMG_LoadSizedSVG_IO(3)"
name: "img_loadsizedsvg_io"
section: "3"
letter: "i"
url: "/docs/linux/man/3-img_loadsizedsvg_io/"
description: "IMG_LoadSizedSVG_IO – Load an SVG image, scaled to a specific size."
---

<p>IMG_LoadSizedSVG_IO – Load an SVG image, scaled to a specific size.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3_image/SDL_image.h&gt;
SDL_Surface * IMG_LoadSizedSVG_IO(SDL_IOStream *src, int width, int height);</code></pre><h2>DESCRIPTION</h2>
<p>Since SVG files are resolution-independent, you specify the size you would like the output image to be and it will be generated at those dimensions.</p>
<p>Either width or height may be 0 and the image will be auto-sized to preserve aspect ratio.</p>
<p>When done with the returned surface, the app should dispose of it with a call to SDL_DestroySurface().</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>src</i></dt> 
<dd>an SDL_IOStream to load SVG data from.</dd> 
<dt><i>width</i></dt> 
<dd>desired width of the generated surface, in pixels.</dd> 
<dt><i>height</i></dt> 
<dd>desired height of the generated surface, in pixels.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns a new SDL surface, or NULL on error.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL_image 3.0.0.</p>
 <h2>SEE ALSO</h2>
<p><b>IMG_LoadSVG_IO</b>(3)</p>
