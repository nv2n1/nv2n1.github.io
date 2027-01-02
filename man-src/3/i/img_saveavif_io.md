---
title: "IMG_SaveAVIF_IO(3)"
name: "img_saveavif_io"
section: "3"
letter: "i"
url: "/docs/linux/man/3-img_saveavif_io/"
description: "IMG_SaveAVIF_IO – Save an SDL_Surface into AVIF image data, via an SDL_IOStream."
---

<p>IMG_SaveAVIF_IO – Save an SDL_Surface into AVIF image data, via an SDL_IOStream.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3_image/SDL_image.h&gt;
bool IMG_SaveAVIF_IO(SDL_Surface *surface, SDL_IOStream *dst, bool closeio, int quality);</code></pre><h2>DESCRIPTION</h2>
<p>If you just want to save to a filename, you can use <b>IMG_SaveAVIF</b>() instead.</p>
<p>If <b>closeio</b> is true, <b>dst</b> will be closed before returning, whether this function succeeds or not.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>surface</i></dt> 
<dd>the SDL surface to save.</dd> 
<dt><i>dst</i></dt> 
<dd>the SDL_IOStream to save the image data to.</dd> 
<dt><i>closeio</i></dt> 
<dd>true to close/free the SDL_IOStream before returning, false to leave it open.</dd> 
<dt><i>quality</i></dt> 
<dd>the desired quality, ranging between 0 (lowest) and 100 (highest).</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true on success or false on failure; call SDL_GetError() for more information.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL_image 3.0.0.</p>
 <h2>SEE ALSO</h2>
<p><b>IMG_SaveAVIF</b>(3)</p>
